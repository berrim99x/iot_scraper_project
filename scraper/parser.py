from bs4 import BeautifulSoup


def extract_iot_data(html_content):
    """
    تقوم هذه الدالة بتحليل كود HTML واستخراج بيانات أبحاث الـ IoT.
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    results = []

    # موقع arXiv يضع النتائج في قوائم لها class معين
    articles = soup.find_all('li', class_='arxiv-result')

    for article in articles:
        try:
            # استخراج العنوان
            title_tag = article.find('p', class_='title')
            title = title_tag.text.strip() if title_tag else "بدون عنوان"

            # استخراج المؤلفين
            authors_tag = article.find('p', class_='authors')
            authors = authors_tag.text.replace('Authors:', '').strip() if authors_tag else "غير معروف"

            # استخراج الرابط
            link_tag = article.find('p', class_='list-title').find('a')
            link = link_tag['href'] if link_tag else "لا يوجد رابط"

            results.append({
                'Title': title,
                'Authors': authors,
                'Link': link
            })
        except Exception as e:
            print(f"[-] خطأ أثناء استخراج عنصر معين: {e}")
            continue

    return results