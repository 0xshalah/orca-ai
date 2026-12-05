# Orca AI

Repo: <https://github.com/0xshalah/orca-ai> (private)

Workspace bersama untuk membangun **Orca AI** dengan banyak worker AI.

Repo ini bukan sekadar kode aplikasi. Repo ini adalah **sumber konteks tunggal**: tujuan, arsitektur, aturan worker, task graph, dan gate verifikasi. Setiap worker — Hermes, Codex, Claude Code, opencode, atau agent lain — membaca konteks yang sama sebelum menyentuh kode.

## Status

Fase 0: scaffold. Yang sudah ada:

- CLI `orca` untuk membaca konteks, goals, task board, dan status.
- Task graph berbasis Markdown di `tasks/`.
- Aturan worker dan alur worktree di `AGENTS.md` + `docs/WORKERS.md`.
- Arsitektur dan roadmap di `docs/`.
- CI dasar dan unit test.

Yang belum ada: orchestrator runtime, adapter worker, artifact store, dashboard. Itu tugas fase berikutnya.

Verifikasi lokal adalah sumber kebenaran: `python -m unittest discover -s tests -v` dan `python -m orca_ai doctor`. Workflow GitHub Actions disertakan, tetapi Actions pada akun ini mungkin nonaktif; jangan menganggap CI sebagai bukti tanpa melihat run-nya.

## Quick start

```bash
# Dari root repo
python -m orca_ai context      # konteks lengkap + goals
python -m orca_ai goals        # tujuan dan metrik
python -m orca_ai status       # ringkasan task board
python -m orca_ai tasks        # daftar task
python -m orca_ai next         # task siap dikerjakan
python -m orca_ai claim TASK-001 --worker builder-1
python -m orca_ai doctor       # cek repo, task graph, dependency
```

Windows: bisa juga double-click/`orca.cmd context`.

## Alur banyak worker

1. Operator membaca `python -m orca_ai context`.
2. `python -m orca_ai next` memilih task yang siap.
3. Worker membuat worktree terisolasi:

   ```bash
   python -m orca_ai new-worker builder-1 --task TASK-001
   ```

   Perintah itu mencetak `git worktree add` dan branch yang harus dipakai.
4. Worker hanya menyentuh file dalam scope task. Satu task = satu worker = satu branch.
5. Worker menjalankan acceptance command, commit, lalu `python -m orca_ai review TASK-001`.
6. Reviewer memeriksa diff + evidence. Kalau lolos, `python -m orca_ai approve TASK-001`.
7. Merge ke `main` lewat gate, bukan langsung dari worktree.

## Struktur repo

```
AGENTS.md                 aturan untuk semua worker
GOLDEN-PROMPT.md          brief self-contained untuk builder pertama
docs/
  CONTEXT.md              konteks, aktor, asumsi, batasan
  GOALS.md                north star, P0/P1/P2, metrik, non-goals
  COMMANDS.md             cheat sheet semua perintah
  ARCHITECTURE.md         komponen, data model, lifecycle
  WORKERS.md              peran, kontrak, worktree, report
  ROADMAP.md              fase dan exit criteria
  DECISIONS.md            ADR
  RINGKASAN_ID.md         ringkasan bahasa Indonesia
tasks/                    task graph (Markdown + frontmatter)
workers/                  brief per peran
templates/                template report
orca_ai/                  CLI Python (stdlib)
tests/                    unit test
```

## Aturan keras

- **Satu task per worker.** Jangan mengerjakan dua task sekaligus.
- **Jangan push ke `main`.** Worker hanya push branch `worker/<nama>/<task>`.
- **Jangan commit rahasia.** Tidak ada API key, token, cookie, atau data pribadi.
- **Jangan menambah dependency** tanpa persetujuan operator.
- **Jangan klaim selesai tanpa acceptance command + evidence.**
- **Jangan mengubah file di luar scope task**; kalau perlu, buat task baru.

## Lisensi

MIT.
