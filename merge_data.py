import os

# تنظیمات
INPUT_FOLDER = "raw_data"
OUTPUT_FILE = "final_dataset.txt"

def merge_text_files():
    # ۱. اگر فایل نهایی از قبل وجود دارد، پاکش کن تا داده تکراری نشود
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)
        print("🗑️ فایل خروجی قدیمی پاک شد.")

    # ۲. گرفتن لیست تمام فایل‌های متنی داخل پوشه
    all_files = os.listdir(INPUT_FOLDER)
    txt_files = [f for f in all_files if f.endswith(".txt")]
    
    print(f"📂 تعداد {len(txt_files)} فایل پیدا شد. در حال ادغام...")

    # ۳. باز کردن فایل نهایی برای نوشتن
    with open(OUTPUT_FILE, "w", encoding="utf-8") as outfile:
        
        total_stories_size = 0
        
        for filename in txt_files:
            file_path = os.path.join(INPUT_FOLDER, filename)
            
            try:
                with open(file_path, "r", encoding="utf-8") as infile:
                    content = infile.read()
                    
                    # نوشتن محتوا در فایل اصلی
                    outfile.write(content)
                    
                    # محض احتیاط: یک خط جدید اضافه می‌کنیم که فایل بعدی به قبلی نچسبد
                    # (اگر اسکرپر قبلی شما در آخر فایل enter نزده باشد، این خط نجات‌بخش است)
                    if not content.endswith("\n"):
                        outfile.write("\n")
                    
                    print(f"   ✅ فایل {filename} اضافه شد.")
                    total_stories_size += len(content)
            
            except Exception as e:
                print(f"   ❌ خطا در خواندن {filename}: {e}")

    print("\n" + "="*40)
    print(f"🎉 عملیات تمام شد!")
    print(f"💾 فایل نهایی: {OUTPUT_FILE}")
    print(f"📊 حجم تقریبی کاراکترها: {total_stories_size:,}")
    print("="*40)

if __name__ == "__main__":
    merge_text_files()