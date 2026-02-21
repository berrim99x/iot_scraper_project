import requests
import time


def fetch_html(url):
    """
    تقوم هذه الدالة بجلب محتوى الصفحة (HTML) من الرابط المعطى.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # التأكد من نجاح الطلب

        # عرض جزء من الكود المصدري على الشاشة لتلبية المتطلب الأول
        print(f"[+] تم جلب الصفحة بنجاح. أول 100 حرف من كود HTML:\n{response.text[:100]}...\n")

        return response.text
    except requests.exceptions.RequestException as e:
        print(f"[-] خطأ أثناء جلب الصفحة: {e}")
        return None
