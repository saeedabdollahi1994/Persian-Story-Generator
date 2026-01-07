# model_engine.py
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

class StoryGenerator:
    
    def __init__(self):
        self.model_name = "./my_story_model"
        self.my_cache_path = "D:/AI_Models"
        print("⏳ در حال بارگذاری مدل...")
        
        # TODO 1: توکنایزر را لود کنید (از کلاس AutoTokenizer)
        # self.tokenizer = ...
        self.tokenizer = AutoTokenizer.from_pretrained(
            self.model_name,
            cache_dir = self.my_cache_path

        )
        # TODO 2: مدل را لود کنید (از کلاس AutoModelForCausalLM)
        # self.model = ...
        self.model = AutoModelForCausalLM.from_pretrained(self.model_name,
                                            cache_dir = self.my_cache_path
        )
        # نکته حرفه‌ای: اگر GPU دارید، خط زیر را هم اضافه کنید
        # if torch.cuda.is_available():
        #     self.model = self.model.cuda()
        if torch.cuda.is_available():
            self.model = self.model.cuda()
        
    def generate(self, start_text, temperature=0.7, max_new_tokens=100):
        # TODO 3: متن را به input_ids تبدیل کنید
        # inputs = self.tokenizer(start_text, return_tensors='pt')
        # if torch.cuda.is_available():
        #     inputs = inputs.to("cuda")
        inputs = self.tokenizer(start_text,return_tensors = 'pt')
        input_ids = inputs['input_ids']

        if torch.cuda.is_available():
            input_ids = input_ids.to("cuda")

        # TODO 4: مدل را اجرا کنید (model.generate)
        # یادتان باشد do_sample=True را فعال کنید
        # output = ...
        output = self.model.generate(input_ids,
                                    max_new_tokens = max_new_tokens,
                                    temperature = temperature,
                                    do_sample=True,
                                    pad_token_id = self.tokenizer.eos_token_id,
                                    repetition_penalty=1.3,
                                    top_k = 50,
                                    top_p = 0.95,
                                    no_repeat_ngram_size = 3
                                    )
        # TODO 5: دیکود کنید و متن تمیز را برگردانید
        # generated_text = ...
        # return generated_text
        generated_text = self.tokenizer.decode(output[0], skip_special_tokens= True)
        return generated_text