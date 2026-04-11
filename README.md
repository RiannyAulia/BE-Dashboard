# BE-Dashboard-Django

Backend dashboard setara fitur dari implementasi Flask, menggunakan Django + PyMongo.

## Fitur utama
- SSE endpoint: `GET /stream`
- Health endpoint: `GET /health`
- Background updater (default tiap 5 detik)
- Cache in-memory untuk payload dashboard
- KPI, chart, waiting table, status engine, dan waiting-hours logic yang setara

## Setup
1. Buat virtual environment dan aktifkan.
2. Install dependency:
   ```bash
   pip install -r requirements.txt
   ```
3. Salin `.env.example` menjadi `.env`, lalu sesuaikan nilainya.
4. Jalankan server:
   ```bash
   python manage.py runserver
   ```

## Endpoint
- `GET /stream`: stream data dashboard format `text/event-stream`
- `GET /health`: cek status service

## Seeder Data
Gunakan command berikut untuk mengisi sample data ke koleksi `conversations` dan `messages`:

```bash
python manage.py seed_dashboard_data --conversations 80 --max-messages 10 --days 10 --reset
```

Opsi yang tersedia:
- `--conversations`: jumlah conversation yang dibuat (default: 50)
- `--max-messages`: maksimum pesan per conversation (default: 8)
- `--days`: rentang hari data ke belakang (default: 7)
- `--reset`: hapus data `conversations/messages` dulu sebelum seeding
- `--seed`: random seed untuk hasil reproducible (default: 42)

## Catatan
- Background updater dinyalakan saat aplikasi startup.
- Payload SSE mempertahankan key: `kpi`, `charts`, `waiting`, `last_updated`.
