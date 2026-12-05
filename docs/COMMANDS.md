# Commands — Orca AI

Semua perintah dijalankan dari root repo. Di Windows bisa ganti `python -m orca_ai` dengan `orca.cmd`.

## Baca konteks dan tujuan

```bash
python -m orca_ai context    # AGENTS.md + docs/CONTEXT.md + docs/GOALS.md
python -m orca_ai goals      # docs/GOALS.md saja
python -m orca_ai where      # path root repo
```

`context` adalah perintah utama yang menjelaskan: siapa worker, apa misinya, apa tujuannya, apa aturannya, dan apa yang sedang dikerjakan.

## Task board

```bash
python -m orca_ai tasks              # tabel semua task
python -m orca_ai status             # hitungan status + task aktif
python -m orca_ai next               # task siap berikutnya
python -m orca_ai brief TASK-001     # brief lengkap satu task
```

## Siklus satu worker

```bash
python -m orca_ai claim TASK-001 --worker builder-1
python -m orca_ai new-worker builder-1 --task TASK-001
# jalankan perintah git worktree yang dicetak, lalu masuk ke worktree
python -m orca_ai brief TASK-001
# implementasi + test + evidence
python -m orca_ai review TASK-001
```

`review` berarti "siap diperiksa", bukan "disetujui". Reviewer lain menjalankan:

```bash
python -m orca_ai approve TASK-001
```

Kalau worker berhenti atau task perlu dikembalikan:

```bash
python -m orca_ai release TASK-001
```

## Dependency

```bash
python -m orca_ai sync
```

`sync` mengubah task `blocked` menjadi `ready` hanya kalau semua dependency-nya `done`.

## Verifikasi

```bash
python -m orca_ai doctor
python -m unittest discover -s tests -v
```

`doctor` memeriksa file wajib, ID duplikat, dependency hilang, cycle, status invalid, dan `in_progress` tanpa owner.

## Contoh banyak worker

Worker 1:

```bash
python -m orca_ai next
python -m orca_ai claim TASK-001 --worker builder-1
python -m orca_ai new-worker builder-1 --task TASK-001
```

Worker 2 (setelah TASK-001 selesai dan `sync`):

```bash
python -m orca_ai sync
python -m orca_ai next
python -m orca_ai claim TASK-002 --worker builder-2
python -m orca_ai new-worker builder-2 --task TASK-002
```

Satu worker = satu task = satu branch. Jangan pakai worktree yang sama.
