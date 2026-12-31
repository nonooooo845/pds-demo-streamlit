import pandas as pd

data = {
    "JUDUL": [
        "Analisis Data Mahasiswa",
        "Sistem Informasi Akademik",
        None,
        "Pengembangan Aplikasi Web"
    ],
    "keilmuan": [
        "Data Science",
        "Sistem Informasi",
        "Data Science",
        "Teknik Informatika"
    ]
}

df = pd.DataFrame(data)
df.to_excel("data_skp_2.xlsx", index=False)