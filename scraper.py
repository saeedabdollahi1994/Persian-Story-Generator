import requests
from bs4 import BeautifulSoup
import os

# TODO: آدرس دقیق صفحه‌ای که در عکس فرستادید را اینجا بنویسید
MAIN_URL = "https://roozaneh.net/fun/sms/%D8%AF%D8%A7%D8%B3%D8%AA%D8%A7%D9%86-%DA%A9%D9%88%D8%AA%D8%A7%D9%87-%D9%88-%D8%AE%D9%88%D8%A7%D9%86%D8%AF%D9%86%DB%8C/" 
OUTPUT_FILE = "stories_roozaneh.txt"

def get_soup(url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return BeautifulSoup(response.content, 'html.parser')
    except Exception as e:
        print(f"❌ خطا در دریافت لینک: {e}")
        return None

def scrape_blockquotes():
    # ۱. اگر فایل قدیمی هست، پاکش کن (یا اگر می‌خواهید اضافه شود، این بخش را حذف کنید)
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)
        print("🗑️ فایل قدیمی پاک شد.")

    print(f"🔍 در حال خواندن صفحه: {MAIN_URL}")
    soup = get_soup(MAIN_URL)
    
    if not soup:
        return

    # ۲. پیدا کردن تمام بلوک‌های نقل قول (Blockquotes)
    # کلاس طولانی بود، اما معمولاً بخش اول کلاس (wp-block-quote) برای پیدا کردنش کافی و امن‌تر است
    story_blocks = soup.find_all('blockquote', class_='wp-block-quote')
    
    print(f"✅ تعداد {len(story_blocks)} داستان در این صفحه پیدا شد. شروع استخراج...")

    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        count = 0
        for block in story_blocks:
            # ۳. استخراج پاراگراف‌های داخل هر بلوک
            paragraphs = block.find_all('p')
            
            # چسباندن متن پاراگراف‌ها به هم
            full_story = ""
            for p in paragraphs:
                # حذف فاصله‌های اضافی و کاراکترهای نامرئی مثل &zwnj;
                text = p.get_text(strip=True)
                if text:
                    full_story += text + "\n"
            
            # ۴. ذخیره در فایل (فقط اگر متنی پیدا شد)
            if len(full_story) > 20: # شرط طول برای حذف بلوک‌های خالی احتمالی
                f.write(full_story)
                f.write("\n<|endoftext|>\n") # توکن پایان فراموش نشود
                count += 1
                print(f"   ✅ داستان شماره {count} ذخیره شد.")
            else:
                print("   ⚠️ بلوک خالی یا خیلی کوتاه نادیده گرفته شد.")

    print("\n" + "="*40)
    print(f"🎉 تمام شد! {count} داستان به فایل {OUTPUT_FILE} اضافه شد.")
    print("="*40)

if __name__ == "__main__":
    if MAIN_URL == "LINK_SITE_JADID_RA_INJA_BEZARID":
        print("⛔ خطا: لطفاً ابتدا لینک سایت را در متغیر MAIN_URL در خط ۵ کد قرار دهید!")
    else:
        scrape_blockquotes()