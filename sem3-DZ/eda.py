import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 5)

print("=== ЗАГРУЗКА ДАТАСЕТА ===")
df = pd.read_csv("dataset.csv")
print(f"Загружено строк: {len(df)}, столбцов: {len(df.columns)}")

print("\n=== 3.1. ПЕРВИЧНЫЙ ОСМОТР ===")
print(f"Размер (строки, столбцы): {df.shape}")
print("\nПервые 5 строк:")
print(df.head())
print("\nТипы данных:")
print(df.dtypes)
print("\nИнформация о данных (info):")
df.info()

print("\n=== 3.2. ПРОВЕРКА КАЧЕСТВА ДАННЫХ ===")
print("Количество пропусков по столбцам:")
print(df.isna().sum())
print("\nДоля пропусков (в %):")
print(df.isna().mean() * 100)
print(f"\nКоличество полных дубликатов строк: {df.duplicated().sum()}")

print("\nЛогические ошибки:")
print(f"Мин. год: {df['year'].min()}, Макс. год: {df['year'].max()}")
print(f"Мин. высота: {df['height_m'].min()}, Макс. высота: {df['height_m'].max()}")

print("\n=== 3.3. ОПИСАТЕЛЬНАЯ СТАТИСТИКА ===")
print("Числовые признаки:")
print(df.describe())
print("\nКатегориальные признаки:")
print(df.describe(include="object"))

print(f"\nАсимметрия по высоте (skew): {df['height_m'].skew():.3f}")

print("\n=== 3.5. ПОИСК ВЫБРОСОВ (Правило IQR) ===")
Q1 = df['height_m'].quantile(0.25)
Q3 = df['height_m'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df['height_m'] < lower_bound) | (df['height_m'] > upper_bound)]
print(f"Границы: [{lower_bound:.1f}, {upper_bound:.1f}] метров")
print(f"Количество выбросов по высоте: {len(outliers)}")
if len(outliers) > 0:
    print("Примеры выбросов:")
    print(outliers[['name', 'height_m']].head())

print("\n=== 3.6. СВЯЗИ МЕЖДУ ПРИЗНАКАМИ ===")

print("Корреляция Пирсона (высота vs этажи):")
print(df[['height_m', 'floors']].corr(method='pearson').iloc[0, 1])

print("Корреляция Спирмена (высота vs этажи):")
print(df[['height_m', 'floors']].corr(method='spearman').iloc[0, 1])

print("\nМатрица корреляций для числовых признаков:")
numeric_df = df.select_dtypes(include=[np.number])
print(numeric_df.corr())

print("\nСредняя высота (м) по странам (Топ-5 по количеству зданий):")
top_countries = df['country'].value_counts().head(5).index
print(df[df['country'].isin(top_countries)].groupby('country')['height_m'].agg(['count', 'mean', 'median']))

print("\n=== ПОСТРОЕНИЕ ГРАФИКОВ ===")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.histplot(df['height_m'], bins=20, kde=True, ax=axes[0])
axes[0].set_title('Гистограмма высоты зданий')
axes[0].set_xlabel('Высота (м)')

sns.boxplot(x=df['height_m'], ax=axes[1])
axes[1].set_title('Boxplot высоты (выбросы)')
axes[1].set_xlabel('Высота (м)')
plt.tight_layout()
plt.savefig('plot_1_height_distribution.png', dpi=300)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.scatterplot(data=df, x='floors', y='height_m', hue='country', legend=False, ax=axes[0])
axes[0].set_title('Связь высоты и этажей')
axes[0].set_xlabel('Количество этажей')
axes[0].set_ylabel('Высота (м)')

sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f", ax=axes[1])
axes[1].set_title('Тепловая карта корреляций')
plt.tight_layout()
plt.savefig('plot_2_correlations.png', dpi=300)

plt.figure(figsize=(10, 5))
country_counts = df['country'].value_counts().head(10)
sns.barplot(x=country_counts.values, y=country_counts.index, palette='viridis')
plt.title('Топ-10 стран по количеству высотных зданий')
plt.xlabel('Количество зданий')
plt.ylabel('Страна')
plt.tight_layout()
plt.savefig('plot_3_top_countries.png', dpi=300)

print("\nГрафики сохранены в папку с проектом.")
plt.show()