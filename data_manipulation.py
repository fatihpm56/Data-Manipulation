# -*- coding: utf-8 -*-
"""FatihPM_assignment_data_manipulation

Anda berperan sebagai seorang Data Analyst yang diminta oleh HR Department untuk melakukan analisis terhadap data karyawan perusahaan. Gunakan dataset yang telah diberikan dan lakukan proses data manipulation untuk menghasilkan insight yang dapat membantu pengambilan keputusan.

# Task 1 — Basic Data Exploration (5 Points)

Lakukan eksplorasi awal terhadap dataset.

Requirements
- Tampilkan 5 data pertama (0 Points).
- Tampilkan informasi dataset (1 Points).
- Tampilkan jumlah baris dan kolom (1 Points).
- Tampilkan tipe data setiap kolom (1 Points).
- Berikan minimal 2 insight awal dari dataset (2 Points).
"""

import pandas as pd

data = 'employee_data_assignment.csv'

df = pd.read_csv(data)

df.head()

df.info()

df

df.describe()

"""**INSIGHT**
- Dataset memiliki 6 kolom dan 1350 baris tanpa adanya duplicate data pada employee_id dan missing value pada data, maka dari itu dataset siap digunakan
- Rata2 gaji karyawan 14.8 juta, sedangkan median gaji 14.7 juta. nilai yang hampir sama menunjukkan nilai distribusi gaji seimbang atau tidak adanya nilai ekstrim (outlier)

# Task 2 — Selecting, Filtering & Sorting Data (15 Points)

## A. Selecting Data (2 Points)
Tampilkan:
- employee_name
- department
- salary

## B. Filtering Data (7 Points)
Tampilkan:
- Seluruh karyawan dari departemen Marketing dan Finance.
- Seluruh karyawan dengan salary lebih dari 20.000.000
- Seluruh karyawan dari Jakarta dengan salary dibawah 5.000.000.

## C. Sorting Data (2 Points)
Tampilkan:
- Salary tertinggi ke terendah.
- Salary terendah ke tertinggi.

## Insight (4 Points)
Tuliskan minimal 2 insight dari hasil filtering dan sorting.

###A. Selecting Data
"""

df[['employee_name', 'department', 'salary']]

"""###B. Filtering Data"""

df[(df['department'] == 'Marketing')]

df[(df['department'] == 'Finance')]

df[(df['department'] == 'Marketing') | (df['department'] == 'Finance')]

df[df['salary'] > 20000000]

df[(df['city'] == 'Jakarta') & (df['salary'] < 5000000)]

"""###C. Sorting Data"""

df.sort_values('salary')

df.sort_values('salary', ascending=False)

"""###**Insight**
- Dapat dilihat karyawan yang bekerja sebagai Finance terdiri dari 228 orang dari berbagai daerah, sedangkan yang bekerja sebagai marketing terdiri dari 237 orang
- Karyawan yang memiliki gaji lebih dari 20 juta terdiri dari 190 orang, dan karyawan tidak memiliki gaji di bawah 5 juta
- Karyawan dengan gaji paling besar 21.98 juta sedangkan karyawan dengan gaji paling kecil 7.5 juta

# Task 3 — Group By Analysis (20 Points)

Gunakan fungsi `groupby()`

Hitung:
- Rata-rata salary per department (3 points).
- Total salary per department (3 points).
- Jumlah employee per department (3 points).
- Multiple aggregation untuk setiap department (5 points).

Berikan minimal 3 insight dari hasil agregasi (6 points)
"""

df

df.groupby('department')['salary'].mean()

df.groupby('department')['salary'].sum()

df.groupby('department')['employee_name'].count()

df.groupby('department').agg({
    'salary':['mean','max','min'],
    'employee_id':'count'
})

"""**Insight**
- Pada hasil agregasi kita ketahui bahwa karyawan terbanyak berada pada department marketing, operations. Sedangkan karyawan terdikit pada department IT
- Department sales memiliki rata2 gaji tertinggi sebesar 15.24 juta, sedangkan department operations memiliki rata2 gaji terendah sebesar 14.55 juta
- Gaji karyawan paling kecil berada pada department Sales dan HR sebesar 7.5 juta

# Task 4 — Datetime Manipulation (15 Points)

Gunakan kolom `join_date`

## A. Extract Datetime Components (4 points)
Buat kolom baru:
- join_year
- join_month
- join_day
- join_month_name

## B. Filtering by Date (4 points)
Tampilkan:
- Employee yang join setelah 1 Januari 2023.
- Employee yang join pada tahun 2024.

## C. Time Calculation (3 points)
Buat kolom baru:
- years_of_service
yang menunjukkan lama bekerja setiap karyawan.

## Insight (4 points)
Tuliskan minimal 2 insight.

###A
"""

df['join_date'] = pd.to_datetime(df['join_date'])

#join_year
df['join_year'] = df['join_date'].dt.year

#join_month
df['join_month'] = df['join_date'].dt.month

#join_year
df['join_year'] = df['join_date'].dt.year

#join_month_name
df['join_month_name'] = df['join_date'].dt.strftime('%B')

df

"""###B"""

df[
    df['join_date'] >= '2023-1-1'
]

df[
    df['join_date'].dt.year == 2024
]

"""###C"""

first_year = df['join_year'].max()

df['years_of_service'] = (
    first_year
    - df['join_year']
)

df

"""###**INSIGHT**
- Dapat kita ketahui ada 592 pekerja yang bergabung setelah 1 Januari 2023
- Selain itu kita mengetahui 298 pekerja yang join pada tahun 2024
- Pada kolom years_of_service kita dapat mengetahui sudah berapa lama pekerja bergabung

# Task 5 — Data Transformation (15 Points)
## A. Normalization (5 points)

- Lakukan Min-Max Scaling pada kolom: `salary`
- Buat kolom: `salary_normalized`

## B. Standardization (5 points)
- Lakukan Z-Score Standardization pada kolom: `salary`
- Buat kolom: `salary_zscore`

## C. Value Mapping (5 points)
Buat kolom: `salary_level`
Aturan:
- Low: < 10 juta
- Medium: 10-15 juta
- High: > 15 juta

###A
"""

salary_min = df['salary'].min()
salary_max = df['salary'].max()

df['salary_normalized'] = (
    (df['salary'] - salary_min)
    /
    (salary_max - salary_min)
)

df[
    ['salary', 'salary_normalized']
].head()

"""###B"""

salary_mean = df['salary'].mean()
salary_std = df['salary'].std()

df['salary_zscore'] = (
    (df['salary'] - salary_mean)
    /
    salary_std
)

df[
    ['salary', 'salary_zscore']
].head()

"""###C"""

def salary_level(salary):
  if salary < 10000000:
    return 'Low'
  elif salary <= 15000000:
    return 'Medium'
  else:
    return 'High'

df['salary_level'] = (
    df['salary']
    .apply(salary_level)
)

df[
    ['salary', 'salary_level']
].head()

"""# Task 6 — Feature Engineering (20 Points)

Buat minimal 3 feature baru (dibebaskan) (15 points).
Contoh:
- Feature 1: years_of_service
- Feature 2: high_salary_flag
- Feature 3: salary_category

Tuliskan minimal 3 insight dari feature yang dibuat (5 points).
"""

df.head()

#membuat dataset baru, untuk mempermudah dalam melihat data yang berisikan kolom yang dibutuhkan

df2 = df[
    ['employee_id','salary', 'join_date', 'join_year']
].copy()

df2

#feature 1

first_year = df['join_year'].max()

df2['year_of_service'] = (first_year - df['join_year'])

df2

"""**Insight**: dari data tersebut kita menambahkan kolom `join_year` untuk mengetahui persis karyawan sudah join seberapa lama"""

#feature 2

first_date = df['join_date'].max()

df2['date_of_service'] = (first_date - df['join_date'])

df2

"""**Insight**: Feature 2 ini menambahkan kolom `date_of_service` untuk mengetahui seberapa lama karyawan bekerja dalam hitungan rapi, bisa kita berikan bonusan untuk karyawan yang loyal pada perusahaan ini"""

#uji coba untuk mengurutkan berdasarkan service terlama

df2.sort_values(by='date_of_service', ascending=False)

#feature 3

def salary_level(salary):
  if salary < 10000000:
    return 'Low'
  elif salary <= 15000000:
    return 'Medium'
  else:
    return 'High'

df2['salary_level'] = (
    df['salary']
    .apply(salary_level)
)

df2

"""**Insight**: Feature 3 ini menambahkan kolom `salary_level` untuk mengetahui tingkat salary yang diterima oleh pekerja dengan memberikan level sesuai gaji

# Business Question (10 Points)

Jawab pertanyaan berikut:

1. Departemen mana yang memiliki rata-rata salary tertinggi?

2. Kota mana yang memiliki total salary terbesar?

3. Berapa persen employee yang termasuk kategori High Salary?

4. Apakah employee dengan masa kerja lebih lama cenderung memiliki salary yang lebih tinggi?

Jelaskan berdasarkan hasil analisis Anda.

##1. Sales merupakan department yang memiliki rata-rata salary tertinggi dibandingkan department yang lain
"""

df.groupby('department')['salary'].mean()

"""##2. Makassar merupakan kota dengan total salary terbesar dibandingkan kota yang lainnya"""

df.groupby('city')['salary'].sum()

df.groupby("city")["salary"].sum().sort_values(ascending=False)

"""##3. Employee dengan kategori High Salary terdapat sebanyak 48% dari total employee"""

df.groupby('salary_level')['employee_id'].count() / len(df) * 100 #untuk mengetahui persentase nya

"""##4. Dapat dilihat pada tabel tabel di bawah, kenyataannya employee dengan masa kerja yang lebih lama tidak menentukan employee memiliki salary tinggi"""

df2.sort_values(by='date_of_service', ascending=False)