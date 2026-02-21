import pandas as pd


def save_to_csv(data_list, filename):
    """
    تقوم هذه الدالة بحفظ البيانات المستخرجة في ملف CSV باستخدام pandas.
    """
    if not data_list:
        print("[-] لا توجد بيانات لحفظها.")
        return

    df = pd.DataFrame(data_list)
    df.to_csv(filename, index=False, encoding='utf-8-sig')
    print(f"[+] تم حفظ {len(df)} سجل بنجاح في ملف '{filename}'.")