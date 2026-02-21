import time
from scraper.fetcher import fetch_html
from scraper.parser import extract_iot_data
from scraper.storage import save_to_csv


def main():
    print("=== بدء مشروع استخراج 1500 سجل بيانات IoT ===")

    # الرابط الأساسي للبحث في arXiv مع تحديد حجم الصفحة (200 نتيجة لكل صفحة)
    base_url = 'https://arxiv.org/search/?query="Internet+of+Things"&searchtype=all&abstracts=show&order=-announced_date_first&size=200&start='

    all_iot_data = []
    # تم رفع الهدف إلى 1500 سجل بناءً على طلبك
    target_records = 1500
    start_index = 0

    # الاستمرار في السحب طالما لم نصل للعدد المطلوب
    while len(all_iot_data) < target_records:
        url = f"{base_url}{start_index}"
        print(f"\n[*] جاري سحب البيانات من الرابط (البداية من السجل {start_index}):\n{url}")

        # 1. جلب محتوى الصفحة وعرض الكود المصدري (متطلب رقم 1 [cite: 10])
        html = fetch_html(url)
        if not html:
            print("[-] توقف البرنامج بسبب فشل في الوصول للموقع.")
            break

        # 2. استخراج البيانات باستخدام BeautifulSoup (متطلب رقم 2 [cite: 11])
        extracted_data = extract_iot_data(html)
        if not extracted_data:
            print("[-] انتهت النتائج المتاحة في الموقع.")
            break

        all_iot_data.extend(extracted_data)
        current_count = len(all_iot_data)
        print(f"[+] تم تجميع {current_count} سجل حتى الآن...")

        # الانتقال للصفحة التالية (بما أن الصفحة تعرض 200، نزيد العداد بمقدار 200)
        start_index += 200

        # تنبيه احترافي: الانتظار قليلاً لتجنب الحظر (Politeness Policy)
        if len(all_iot_data) < target_records:
            print("[...] انتظار لمدة 3 ثوانٍ قبل طلب الصفحة التالية لحماية الـ IP...")
            time.sleep(3)

    # 3. حفظ أول 1500 نتيجة فقط في ملف CSV باستخدام pandas (متطلب رقم 3 [cite: 7, 11])
    final_data = all_iot_data[:target_records]
    save_to_csv(final_data, 'iot_research_1500.csv')

    print(f"\n=== تم الانتهاء! إجمالي البيانات المحفوظة: {len(final_data)} سجل ===")


if __name__ == "__main__":
    main()