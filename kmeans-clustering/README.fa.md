<div dir="rtl">

# خوشه‌بندی K-Means از صفر

🇬🇧 [English version](README.md)

پیاده‌سازی الگوریتم **K-Means** با NumPy و مقداردهی اولیه‌ی **k-means++**، اعمال‌شده روی دیتاست Iris و اعتبارسنجی با scikit-learn.

## امکانات

- پیاده‌سازی K-Means از صفر (گام تخصیص و به‌روزرسانی، شرط همگرایی، مدیریت خوشه‌ی خالی)
- مقداردهی اولیه k-means++ و اجرای چندباره (`best_of_n`)
- انتخاب k با روش **Elbow** و ضریب **Silhouette**
- مقایسه با `sklearn.cluster.KMeans`
- ارزیابی با Inertia، Silhouette و ARI
- نمودارهای PCA
- تست واحد (pytest) و CI با GitHub Actions

## اجرا

</div>

```bash
git clone https://github.com/YOUR_USERNAME/kmeans-clustering.git
cd kmeans-clustering
pip install -r requirements.txt
python main.py
pytest
```

<div dir="rtl">

## روش کار

1. انتخاب k مرکز اولیه با k-means++
2. **تخصیص**: هر نقطه به نزدیک‌ترین مرکز
3. **به‌روزرسانی**: هر مرکز برابر میانگین نقاط خوشه‌اش
4. تکرار تا زمانی که مراکز جابه‌جا نشوند یا به `max_iter` برسیم

## نتایج

| مدل | Inertia | Silhouette | ARI |
|---|---|---|---|
| از صفر | 139.82 | 0.460 | 0.620 |
| scikit-learn | 139.82 | 0.460 | 0.620 |

پیاده‌سازی از صفر دقیقاً همان نتیجه‌ی scikit-learn را می‌دهد.

- Silhouette در k=2 بیشترین مقدار را دارد، چون دو گونه‌ی versicolor و virginica هم‌پوشانی دارند.
- با k=3 گونه‌ی setosa کاملاً جدا می‌شود و ARI برابر ۰٫۶۲ است.

## محدودیت‌ها

- نیاز به تعیین k از قبل
- حساس به مقداردهی اولیه و داده‌های پرت
- فرض خوشه‌های کروی و هم‌اندازه
- نیاز به مقیاس‌بندی ویژگی‌ها

## لایسنس

MIT

</div>
