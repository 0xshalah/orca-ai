# Ringkasan Orca AI (Bahasa Indonesia)

## Ini repo apa?

Repo ini adalah **workspace kerja untuk membangun Orca AI** dengan banyak worker AI. Bukan cuma kode aplikasi: di sini ada konteks, tujuan, aturan worker, task graph, dan gate verifikasi.

Tujuannya satu: **banyak worker bisa kerja di satu repo tanpa kehilangan konteks, tanpa bentrok file, dan tanpa klaim "selesai" yang tidak terbukti.**

## Perintah utama

Dari root repo:

```bash
python -m orca_ai context    # baca konteks + goals + aturan worker
python -m orca_ai goals      # tujuan, metrik, non-goals
python -m orca_ai status     # ringkasan task board
python -m orca_ai tasks      # daftar task
python -m orca_ai next       # task berikutnya yang siap
python -m orca_ai brief TASK-001
python -m orca_ai claim TASK-001 --worker builder-1
python -m orca_ai new-worker builder-1 --task TASK-001
python -m orca_ai review TASK-001
python -m orca_ai approve TASK-001
python -m orca_ai doctor
```

Di Windows bisa pakai `orca.cmd context`, `orca.cmd status`, dst.

## Alur banyak worker

1. Operator baca `context` dan pilih task dari `next`.
2. Worker mengklaim satu task: `claim`.
3. Worker membuat worktree terisolasi: `new-worker`.
4. Worker hanya menyentuh file di scope task.
5. Worker menjalankan acceptance, simpan evidence, commit, lalu `review`.
6. Reviewer lain menjalankan acceptance ulang; kalau lolos, `approve`.
7. Operator merge ke `main` lewat gate, bukan dari worktree.

Satu worker = satu task = satu branch. Tidak ada worktree bersama.

## Aturan keras

- Jangan push ke `main`.
- Jangan commit API key/token/cookie/data pribadi.
- Jangan menambah dependency tanpa izin operator.
- Jangan klaim selesai tanpa command + output + evidence.
- Jangan mengerjakan dua task sekaligus.
- Jangan approve pekerjaan sendiri.

## Status sekarang

Fase 0: scaffold. CLI, task graph, aturan worker, arsitektur, dan test sudah ada. Orchestrator runtime, adapter worker, artifact store, dan dashboard belum. Task berikutnya ada di `tasks/`.

Baca `docs/CONTEXT.md` dan `docs/GOALS.md` untuk versi lengkap.
