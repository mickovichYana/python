import pandas as pd
import matplotlib.pyplot as plt
import warnings
import numpy as np
warnings.filterwarnings('ignore')

pd.set_option('display.max_rows', 100)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', 30)

print("1. ЗАГРУЗКА ДАТАСЕТА И ПЕРВЫЕ 100 СТРОК")
try:
    df_raw = pd.read_csv('Billionaires.csv', encoding='utf-8')
    print(f"Размер: {df_raw.shape[0]} строк, {df_raw.shape[1]} столбцов")
    print("\nПервые 100 строк датасета:")
    print("-" * 100)
    print(df_raw.head(100))
    print("-" * 100)
except FileNotFoundError:
    print("Файл 'Billionaires.csv' не найден")
    exit()
except Exception as e:
    print(f"ошибка при загрузке файла: {e}")
    exit()
print("\n" + "=" * 80)
print("2. АНАЛИЗ И УДАЛЕНИЕ СТОЛБЦОВ С НАИБОЛЬШИМ КОЛИЧЕСТВОМ ПРОПУСКОВ")

# 2. метод info() как в задании
print("Информация о датасете:")
df_raw.info()
# 4 столбца с наибольшим количеством пропусков
missing_values_counts = df_raw.isnull().sum()
print("\nКоличество пропусков в столбцах:")
print(missing_values_counts.sort_values(ascending=False).head(10))
top_4_missing_columns = missing_values_counts.nlargest(4).index.tolist()
print(f"\n4 столбца с наибольшим количеством пропусков: {top_4_missing_columns}")
# Удаляем эти столбцы
df_cleaned = df_raw.drop(columns=top_4_missing_columns)
print(f"После удаления: {df_cleaned.shape[0]} строк, {df_cleaned.shape[1]} столбцов")

print("\n" + "=" * 80)
print("3. СУММАРНЫЙ КАПИТАЛ ВСЕХ МИЛЛИАРДЕРОВ")
# 3. используем finalWorth как в описании
if 'finalWorth' in df_cleaned.columns:
    total_wealth_all = df_cleaned['finalWorth'].sum()
    print(f"Суммарный капитал всех миллиардеров: ${total_wealth_all:,.0f} млн")
else:
    print("Столбец 'finalWorth' не найден")
    total_wealth_all = 0

print("\n" + "=" * 80)
print("4. КОЛИЧЕСТВО МИЛЛИАРДЕРОВ В КАЖДОЙ СТРАНЕ")
# 4. Количество миллиардеров в каждой стране
if 'country' in df_cleaned.columns:
    df_cleaned['country'] = df_cleaned['country'].fillna('Unknown')
    country_counts = df_cleaned['country'].value_counts()
    print(f"Всего уникальных стран: {len(country_counts)}")
    print("\nТоп-15 стран по количеству миллиардеров:")
    print(country_counts.head(15))
else:
    print("Столбец 'country' не найден")
    country_counts = pd.Series(dtype='object')

print("\n" + "=" * 80)
print("5. СТОЛБЧАТАЯ ДИАГРАММА: 10 СТРАН С НАИБОЛЬШИМ КОЛИЧЕСТВОМ МИЛЛИАРДЕРОВ")

# 5. Столбиковая диаграмма для 10 стран
if not country_counts.empty:
    top_10_countries = country_counts.head(10)
    plt.figure(figsize=(12, 6))
    bars = plt.bar(top_10_countries.index, top_10_countries.values, color='pink', edgecolor='black')
    plt.title('10 стран с наибольшим количеством миллиардеров', fontsize=14, fontweight='bold')
    plt.xlabel('Страна', fontsize=12)
    plt.ylabel('Количество миллиардеров', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3, linestyle='--')
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2., height + 0.5,
                 f'{int(height)}', ha='center', va='bottom', fontweight='bold')
    plt.tight_layout()
    plt.savefig('top_10_countries.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("Диаграмма сохранена как 'top_10_countries.png'")
else:
    print("Невозможно построить диаграмму")

print("\n" + "=" * 80)
print("6. МИЛЛИАРДЕРЫ ИЗ США И КИТАЯ СТАРШЕ 70 ЛЕТ")
# 6. Миллиардеры из США и Китая старше 70 лет
required_columns = ['lastName', 'firstName', 'age', 'country']
if all(col in df_cleaned.columns for col in required_columns):
    # Преобразуем возраст в числовой формат
    df_cleaned['age'] = pd.to_numeric(df_cleaned['age'], errors='coerce')
    # Фильтруем по условиям
    usa_china_older_70 = df_cleaned[
        (df_cleaned['country'].isin(['United States', 'China'])) &
        (df_cleaned['age'] > 70)
        ].dropna(subset=['age'])
    if not usa_china_older_70.empty:
        result_df = usa_china_older_70[['lastName', 'firstName', 'age', 'country']].sort_values('age', ascending=False)
        print(f"Найдено {len(result_df)} миллиардеров из США и Китая старше 70 лет:")
        print("-" * 80)
        print(result_df.to_string(index=False))
        print("-" * 80)
    else:
        print("Не найдено миллиардеров из США или Китая старше 70 лет")
else:
    missing_columns = [col for col in required_columns if col not in df_cleaned.columns]
    print(f"ОШИБКА: Не найдены столбцы: {missing_columns}")

print("\n" + "=" * 80)
print("7. МИЛЛИАРДЕРЫ ИЗ РОССИИ И ПРОЦЕНТНОЕ РАСПРЕДЕЛЕНИЕ ИХ КАПИТАЛА")
if 'country' in df_cleaned.columns and 'finalWorth' in df_cleaned.columns:
    # Создаем копию для безопасной работы
    df_for_search = df_cleaned.copy()
    df_for_search['country_lower'] = df_for_search['country'].astype(str).str.lower()
    # Создаем маску для поиска российских миллиардеров
    russia_mask = df_for_search['country_lower'].str.contains('russia|россия|russian federation', na=False)
    russian_billionaires_df = df_for_search[russia_mask].copy()
    if not russian_billionaires_df.empty:
        print(f"Найдено миллиардеров из России: {len(russian_billionaires_df)} человек")
        print("-" * 100)
        print("СПИСОК РОССИЙСКИХ МИЛЛИАРДЕРОВ:")
        print("-" * 100)
        if all(col in russian_billionaires_df.columns for col in ['firstName', 'lastName']):
            russian_billionaires_df['full_name'] = russian_billionaires_df['firstName'] + ' ' + russian_billionaires_df[
                'lastName']
            display_columns_list = ['full_name', 'finalWorth', 'age', 'source']
        elif 'personName' in russian_billionaires_df.columns:
            russian_billionaires_df['full_name'] = russian_billionaires_df['personName']
            display_columns_list = ['full_name', 'finalWorth', 'age', 'source']
        else:
            display_columns_list = ['finalWorth']
        russian_billionaires_df = russian_billionaires_df.sort_values('finalWorth', ascending=False)
        for _, row in russian_billionaires_df.iterrows():
            if 'full_name' in row:
                print(f"{row['full_name']}: ${row['finalWorth']:,.0f} млн", end="")
                if pd.notna(row.get('age')):
                    print(f", возраст: {int(row['age'])} лет", end="")
                if pd.notna(row.get('source')):
                    print(f", источник: {row['source']}", end="")
                print()
            else:
                print(f"Миллиардер: ${row['finalWorth']:,.0f} млн")
        print("-" * 100)
        # Вычисляем суммарный капитал российских миллиардеров
        russian_total_wealth = russian_billionaires_df['finalWorth'].sum()
        print(f"\nСУММАРНЫЙ КАПИТАЛ РОССИЙСКИХ МИЛЛИАРДЕРОВ: ${russian_total_wealth:,.0f} млн")
        if total_wealth_all > 0:
            russian_percentage = (russian_total_wealth / total_wealth_all) * 100
            print(f"ДОЛЯ ОТ ОБЩЕГО КАПИТАЛА ВСЕХ МИЛЛИАРДЕРОВ: {russian_percentage:.2f}%")
        else:
            print("Невозможно вычислить процентное соотношение")
        print("\n" + "-" * 80)
        print("ПОСТРОЕНИЕ КРУГОВОЙ ДИАГРАММЫ")
        # Диаграмма показывает процентное соотношение капиталов российских миллиардеров
        # к суммарному капиталу ВСЕХ миллиардеров
        other_wealth = total_wealth_all - russian_total_wealth
        plt.figure(figsize=(12, 8))
        labels = ['Российские миллиардеры', 'Остальные миллиардеры']
        sizes = [russian_total_wealth, other_wealth]
        colors = ['#ff5733', '#9932cc']
        explode = (0.1, 0)  # Выделяем сектор российских миллиардеров
        wedges, texts, autotexts = plt.pie(sizes, explode=explode, labels=labels, colors=colors,
                                           autopct=lambda
                                               pct: f'{pct:.1f}%\n(${pct / 100 * total_wealth_all:,.0f} млн)',
                                           startangle=90, shadow=True,
                                           textprops={'fontsize': 12, 'fontweight': 'bold'})
        plt.title('ДОЛЯ КАПИТАЛА РОССИЙСКИХ МИЛЛИАРДЕРОВ\nВ ОБЩЕМ КАПИТАЛЕ ВСЕХ МИЛЛИАРДЕРОВ',
                  fontsize=16, fontweight='bold', pad=20)
        plt.legend(wedges, [f'{labels[i]}: ${sizes[i]:,.0f} млн ({sizes[i] / total_wealth_all * 100:.2f}%)'
                            for i in range(len(labels))],
                   title="Детализация:",
                   loc="center left",
                   bbox_to_anchor=(1, 0, 0.5, 1),
                   fontsize=11)
        plt.axis('equal')  # Чтобы диаграмма была круглой
        plt.subplots_adjust(left=0.1, right=0.7, top=0.9, bottom=0.1)
        plt.savefig('russian_wealth_share.png', dpi=300, bbox_inches='tight')
        plt.show()
        print("Круговая диаграмма сохранена как 'russian_wealth_share.png'")
    else:
        print("Миллиардеров из России не найдено в датасете.")
        print("\nУникальные страны в датасете (первые 20):")
        unique_countries_list = df_cleaned['country'].dropna().unique()
        print(sorted(unique_countries_list[:20]))
else:
    print("Не найдены необходимые столбцы")

print("\n" + "=" * 80)
print("8. ГРУППИРОВКА ПО ПОЛУ И ИСТОЧНИКУ БОГАТСТВА")
if 'gender' in df_cleaned.columns and 'source' in df_cleaned.columns:
    temp_df = df_cleaned.copy()
    temp_df['gender'] = temp_df['gender'].fillna('Не указан')
    temp_df['source'] = temp_df['source'].fillna('Не указан')
    gender_source_grouped = temp_df.groupby(['gender', 'source']).size().reset_index(name='count')
    gender_source_grouped = gender_source_grouped.sort_values('count', ascending=False)
    print(f"ОБЩАЯ СТАТИСТИКА:")
    print(f"• Всего уникальных комбинаций 'пол-источник богатства': {len(gender_source_grouped)}")
    print(f"• Общее количество записей: {gender_source_grouped['count'].sum()}")
    print(f"\nСТАТИСТИКА ПО ПОЛУ:")
    gender_summary = temp_df['gender'].value_counts()
    for gender_val, count_val in gender_summary.items():
        percentage = (count_val / len(temp_df)) * 100
        print(f"• {gender_val}: {count_val} человек ({percentage:.1f}%)")
    print(f"\nСТАТИСТИКА ПО ИСТОЧНИКАМ БОГАТСТВА:")
    source_summary = temp_df['source'].value_counts()
    print(f"• Всего уникальных источников: {len(source_summary)}")
    print("\nТОП-5 ИСТОЧНИКОВ БОГАТСТВА:")
    top_5_sources = source_summary.head(5)
    for source_val, count_val in top_5_sources.items():
        percentage = (count_val / len(temp_df)) * 100
        print(f"• {source_val}: {count_val} человек ({percentage:.1f}%)")
    print(f"\nСАМЫЕ РАСПРОСТРАНЕННЫЕ КОМБИНАЦИИ:")
    top_5_combinations = gender_source_grouped.head(5)
    for idx, (_, row) in enumerate(top_5_combinations.iterrows(), 1):
        percentage = (row['count'] / len(temp_df)) * 100
        print(f"{idx}. Пол: {row['gender']}, Источник: {row['source']}")
        print(f"   Количество: {row['count']} человек ({percentage:.1f}%)")
    print("\n" + "-" * 80)
    print("ГРУППИРОВКА ВЫПОЛНЕНА УСПЕШНО")
    print(f"• Создано {len(gender_source_grouped)} групп")
    print(f"• В каждой группе посчитано количество участников")
    print("-" * 80)
else:
    print("ОШИБКА: Не найдены столбцы 'gender' и/или 'source'")

print("\n" + "=" * 80)
print("9. ГРУППИРОВКА ПО КАТЕГОРИИ (ОТРАСЛИ)")
if 'category' in df_cleaned.columns:
    df_cleaned['category'] = df_cleaned['category'].fillna('Unknown')
    industry_counts = df_cleaned['category'].value_counts().sort_values(ascending=False)
    print("Количество миллиардеров по отраслям:")
    print("-" * 80)
    for industry, count_val in industry_counts.items():
        print(f"{industry}: {count_val}")
    print("-" * 80)
    print(f"Всего отраслей: {len(industry_counts)}")
else:
    print("Столбец 'category' не найден")

print("\n" + "=" * 80)
print("10. ГИСТОГРАММА РАСПРЕДЕЛЕНИЯ ПО ВОЗРАСТУ")
if 'age' in df_cleaned.columns:
    age_data_clean = pd.to_numeric(df_cleaned['age'], errors='coerce').dropna()
    if not age_data_clean.empty:
        plt.figure(figsize=(12, 6))
        n_bins = 9
        counts, bins, patches = plt.hist(age_data_clean, bins=n_bins, edgecolor='black',
                                         color='lightblue', alpha=0.7)
        plt.title('Распределение миллиардеров по возрасту (9 диапазонов)',
                  fontsize=14, fontweight='bold')
        plt.xlabel('Возраст', fontsize=12)
        plt.ylabel('Количество миллиардеров', fontsize=12)
        plt.grid(axis='y', alpha=0.3, linestyle='--')
        for i, (count_val, patch) in enumerate(zip(counts, patches)):
            if count_val > 0:
                plt.text(patch.get_x() + patch.get_width() / 2, count_val + 1,
                         f'{int(count_val)}', ha='center', va='bottom', fontweight='bold')
        if len(counts) > 0:
            max_bin_index = np.argmax(counts)
            age_range_start = int(bins[max_bin_index])
            age_range_end = int(bins[max_bin_index + 1])
            plt.axvspan(bins[max_bin_index], bins[max_bin_index + 1], alpha=0.3, color='yellow',
                        label=f'Наибольшее количество: {age_range_start}-{age_range_end} лет')
        mean_age = age_data_clean.mean()
        plt.axvline(mean_age, color='red', linestyle='--', linewidth=2,
                    label=f'Средний возраст: {mean_age:.1f} лет')
        plt.legend()
        plt.tight_layout()
        plt.savefig('age_distribution.png', dpi=300, bbox_inches='tight')
        plt.show()
        print("Гистограмма сохранена как 'age_distribution.png'")

        print(f"\nАНАЛИЗ РЕЗУЛЬТАТОВ:")
        print(f"Больше всего миллиардеров в возрасте от {age_range_start} до {age_range_end} лет")
        print(f"В этом диапазоне {int(counts[max_bin_index])} человек")
        print(f"Средний возраст миллиардера: {mean_age:.1f} лет")
    else:
        print("Нет данных о возрасте для построения гистограммы")
else:
    print("Столбец 'age' не найден")

