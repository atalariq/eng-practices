# Status terjemahan Indonesia

Tanggal pemeriksaan: 2026-12-27. Acuan upstream resmi: `3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c` (HEAD diverifikasi dengan git ls-remote).

Seluruh **14/14 halaman Markdown sumber** memiliki padanan lengkap di `id/`, termasuk README, panduan developer/reviewer, dan halaman keadaan darurat. Sumber Inggris serta workflow publikasi dipertahankan. Konfigurasi menambahkan plugin Jekyll standar untuk Markdown tanpa front matter, halaman README, dan tautan relatif; layout Indonesia menggunakan stylesheet Primer yang sama dan atribut bahasa `id`. README Indonesia tersedia di `/id/` ketika dibangun Jekyll. Tautan sumber memakai commit tetap; header navigasi mengikuti base URL situs.

Status seluruh halaman: diterjemahkan dan diperiksa AI, belum ditinjau manusia. Persentase cakupan tidak berarti sertifikasi mutu atau review independen. Status publikasi terbaru tercatat di bagian publikasi terverifikasi di bawah.

Penulis asli: Google dan kontributor Google Engineering Practices. Perubahan: terjemahan bahasa Indonesia oleh Codex (AI) untuk fork `atalariq`; sumber Inggris tidak diubah. Materi dan terjemahannya menggunakan [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/); lihat [LICENSE](LICENSE). Terjemahan komunitas ini tidak menyiratkan dukungan resmi Google.

Kata “kami”, ketentuan internal, dan status acuan resmi di dalam isi merujuk pada penulis/dokumen Google asli. Label terjemahan pada setiap halaman membedakan fork ini dari sumber tersebut. Seluruh blok kode, termasuk contoh komentar dan percakapan di dalamnya, dipertahankan dalam bahasa Inggris sesuai kebijakan. Contoh naratif di luar blok kode diterjemahkan. Tabel pembagian CL dinormalisasi menjadi tabel Markdown biasa dengan isi yang sama.

Pemeriksaan terukur: `python3 scripts/check-translation.py`. Manifest `TRANSLATION_QA.json` mencatat pemetaan dan hash sumber. Script memeriksa cakupan, hash, heading, anchor sumber, blok kode, target tautan, serta tautan lokal. Pemeriksaan ini tidak membuktikan seluruh nuansa makna; perbandingan makna dilakukan AI dan tetap terbuka untuk kritik pembaca.

Model branch: `master` mencerminkan upstream tanpa perubahan. Terjemahan, workflow publikasi, dan perbaikan hanya masuk ke branch `indonesian`. Pembaruan upstream masuk melalui merge `upstream/master` ke `indonesian`.

Pemeliharaan: periksa upstream per kuartal, tandai halaman terdampak sebagai perlu pembaruan, dan tangani koreksi makna serius tanpa menunggu jadwal. Laporkan melalui [GitHub Issues fork](https://github.com/atalariq/eng-practices/issues), dengan path halaman, kutipan, penjelasan masalah, dan sumber pembanding. Audit ulang lisensi/kredit sebelum memakai karya penerjemah lain.

Pedoman editorial mengikuti kebijakan 1.0 yang disusun dalam workspace Comprehensive Rust; salinan mandiri tersedia di TRANSLATION_GUIDE.md dan TRANSLATION_GLOSSARY.md.

## Hasil validasi aktual

- Audit sumber: 14/14 halaman lulus; hash sumber, jumlah/tingkat heading, anchor sumber, jumlah butir daftar, blok kode, komentar HTML, inline literal, dan target tautan sesuai.
- Build Jekyll 3.10.0 dengan theme Primer 0.6.0 berhasil untuk base URL `/eng-practices`, memakai paket Ruby dari Nix.
- Audit hasil render: 14/14 halaman dan 110 tautan/aset lokal lulus; anchor asli tersedia, HTML memakai `lang="id"`, dan setiap halaman memiliki satu H1.
- Pemeriksaan browser: beranda dan halaman CL kecil terbaca, judul situs benar, tabel menampilkan empat baris data, serta navigasi Tab mencapai tautan sumber. Belum ada review manusia atau deployment.

Perintah build lokal yang digunakan:

```sh
nix shell --impure --expr 'let pkgs = (builtins.getFlake "nixpkgs").legacyPackages.${builtins.currentSystem}; in pkgs.ruby.withPackages (p: [ p.jekyll p.jekyll-theme-primer p.jekyll-readme-index p.jekyll-relative-links p.jekyll-optional-front-matter p.kramdown-parser-gfm ])' --command jekyll build --source . --destination /tmp/eng-practices-id-site --baseurl /eng-practices
python3 scripts/check-rendered-translation.py /tmp/eng-practices-id-site --baseurl /eng-practices
```

Perintah tersebut mengikuti registry Nix lokal, bukan lock dependency yang baru ditambahkan. Workflow GitHub Pages asli tetap menjadi jalur build publikasi proyek.

Beranda situs sekarang mengarah ke jalur baca Indonesia melalui landing page tambahan `index.md`; README Inggris asli tetap utuh. Uji viewport 390 piksel pada halaman CL kecil menghasilkan lebar dokumen 390 piksel tanpa overflow halaman; ini pemeriksaan browser otomatis melalui iframe berukuran tetap, bukan uji perangkat fisik.

Build ulang dari checkout tujuan (termasuk landing page Indonesia) berhasil; audit 14 halaman/110 tautan-aset tetap lulus. Landing page tambahan bukan halaman terjemahan sumber dan tidak dihitung dalam angka 14/14.

## Review independen 2026-11-18

Agent Codex terpisah membaca seluruh 14 pasangan sumber/terjemahan. Tidak ditemukan penghilangan penjelasan atau perubahan kewajiban/negasi; satu koreksi minor membedakan deprecated dari penghentian dukungan telah diterapkan. Review ini dilakukan oleh AI dengan engine Codex yang sama, bukan manusia atau engine berbeda. Workflow publikasi kini memakai action yang dipin ke commit dan konfigurasi fork `/eng-practices`.

## Revisi bahasa 2026-12-27

Upstream belum berubah. Seluruh halaman dibaca ulang dengan Claude Code, dan agen Claude terpisah membaca 12 halaman panduan secara berpasangan. Hasilnya 29 temuan, tidak ada yang berat; koreksinya sudah diterapkan. Perubahan makna yang terpenting: “imagined improvement” kini menjadi peningkatan yang hanya semu, dan reviewer (bukan CL) yang harus kompeten. Ini review AI, bukan manusia.

## Publikasi terverifikasi 2026-11-18

Commit `e32fa76` telah dipublikasikan oleh [workflow GitHub Pages](https://github.com/atalariq/eng-practices/actions/runs/44229637901) yang berhasil. [Situs Indonesia](https://www.atalariq.dev/eng-practices/) serta seluruh 14 halaman terjemahan mengembalikan HTTP 200 dan atribut bahasa `id`. HTTPS diaktifkan. Domain ini diwarisi dari pengaturan Pages akun; tidak ada perubahan DNS atau repository situs pribadi.
