import os
import torch
from transformers import (AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments, TextDataset, DataCollatorForLanguageModeling)


# ==========================================
# ۱. تنظیمات کارخانه (Config)
# ==========================================
# مسیر کش (همان D:/AI_Models)
CACHE_DIR = "D:/AI_Models"
# مدل قدیمی (دانشجوی خام)
BASE_MODEL = "bolbolzaban/gpt2-persian"
# مدل جدید کجا ذخیره شود؟ (محصول نهایی)
OUTPUT_DIR = "./my_story_model"
# کتاب درسی (دیتاست شما)
TRAIN_FILE = "final_dataset.txt"

def train():

    print("آیا GPU در دسترس است؟", torch.cuda.is_available())
    if torch.cuda.is_available():
            print("نام کارت گرافیک:", torch.cuda.get_device_name(0))
    else:
            print("❌ هنوز روی CPU هستیم.")
    # ==========================================
    # ۲. آوردن مدل به گاراج (Load Model)
    # ==========================================
    print("🏗️ در حال آماده‌سازی مدل...")
    
    # TODO 2: توکنایزر را لود کنید
    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL,
                                            cache_dir = CACHE_DIR)
    
    # TODO 3: مدل را لود کنید
    model = AutoModelForCausalLM.from_pretrained(BASE_MODEL,
                                                cache_dir = CACHE_DIR)
    # (اختیاری: اگر GPU دارید مدل را به cuda بفرستید)
    if torch.cuda.is_available():
        model = model.cuda()
    # ==========================================
    # ۳. آماده‌سازی درس‌ها (Dataset)
    # ==========================================
    print("📚 تبدیل داستان‌ها به فرمت مدل...")
    
    # TODO 4: ساخت TextDataset
    # این کلاس فایل متنی را می‌خواند.
    # ورودی‌ها: tokenizer, file_path=TRAIN_FILE, block_size=128
    train_dataset = TextDataset(
        tokenizer=tokenizer,
        file_path=TRAIN_FILE,
        block_size=128
    )
    print(f"📊 تعداد نمونه‌های آموزشی پیدا شده: {len(train_dataset)}")
    # TODO 5: ساخت DataCollator
    # این کلاس داده‌ها را بسته‌بندی می‌کند.
    # ورودی‌ها: tokenizer, mlm=False
    data_collator = DataCollatorForLanguageModeling(tokenizer=tokenizer,mlm=False)

    # ==========================================
    # ۴. تنظیم قوانین آموزش (Hyperparameters)
    # ==========================================
    print("⚙️ تنظیم پارامترها...")
    
    # TODO 6: تعریف TrainingArguments
    # اینجا تعیین می‌کنید آموزش چقدر طول بکشد.
    # پارامترهای مهم:
    # output_dir=OUTPUT_DIR
    # num_train_epochs=3 (تعداد دور)
    # per_device_train_batch_size=4 (تعداد در هر دسته)
    # save_steps=500 (هر چند قدم ذخیره کند)
    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        overwrite_output_dir=True,
        # تغییر مهم ۱: تعداد دورها را زیاد کنید
        num_train_epochs=10,  # قبلاً 3 بود
        per_device_train_batch_size=4,
        save_steps=1000,      # چون طولانی‌تر می‌شود، دیرتر ذخیره کن
        save_total_limit=2,
        # تغییر مهم ۲: سرعت یادگیری را کمی کمتر کنید تا دقیق‌تر یاد بگیرد
        learning_rate=3e-5,   # قبلاً 5e-5 بود
        fp16=True
    )

    # ==========================================
    # ۵. استخدام مربی (Trainer Class)
    # ==========================================
    # TODO 7: ساخت کلاس Trainer
    # این کلاس همه چیزهای بالا را به هم وصل می‌کند.
    # ورودی‌ها: model, args, data_collator, train_dataset
    trainer = Trainer(model=model,args=training_args,
                    data_collator=data_collator,
                    train_dataset=train_dataset)

    # ==========================================
    # ۶. شروع عملیات (Start Training)
    # ==========================================
    print("🔥 شروع آموزش (این مرحله زمان‌بر است)...")
    
    # TODO 8: دستور شروع آموزش را بنویسید
    trainer.train()

    # ==========================================
    # ۷. تحویل موتور جدید (Save)
    # ==========================================
    print("💾 ذخیره مدل نهایی...")
    
    # TODO 9: ذخیره کردن مدل و توکنایزر
    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    
    print(f"✅ پایان! مدل جدید در پوشه {OUTPUT_DIR} آماده است.")

if __name__ == "__main__":
    train()