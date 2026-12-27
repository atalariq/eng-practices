---
layout: indonesian
lang: id
title: "Standar Code Review"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/standard.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="the-standard-of-code-review"></a>

# Standar Code Review

Tujuan utama code review adalah memastikan code health codebase Google secara keseluruhan membaik dari waktu ke waktu. Semua tool dan proses code review dirancang untuk mencapai tujuan ini.

Untuk mencapainya, sejumlah trade-off perlu diseimbangkan.

Pertama, developer harus dapat _membuat kemajuan_ dalam pekerjaannya. Jika Anda tidak pernah memasukkan perbaikan ke codebase, codebase tidak akan pernah membaik. Selain itu, jika reviewer mempersulit masuknya perubahan _apa pun_, developer akan kehilangan dorongan untuk melakukan perbaikan berikutnya.

Di sisi lain, reviewer bertugas memastikan setiap CL memiliki kualitas yang tidak membuat code health codebase secara keseluruhan menurun seiring waktu. Ini tidak selalu mudah, karena codebase sering memburuk akibat penurunan kecil pada code health yang terus terjadi, terutama ketika tim dikejar waktu dan merasa harus mengambil jalan pintas untuk mencapai tujuannya.

Reviewer juga memiliki kepemilikan dan tanggung jawab atas kode yang ditinjaunya. Mereka ingin memastikan codebase tetap konsisten, mudah dipelihara, dan memenuhi semua hal lain yang disebutkan dalam [“Hal yang Perlu Diperiksa dalam Code Review”](looking-for.md).

Karena itu, berikut aturan yang menjadi standar yang kami harapkan dalam code review:

**Secara umum, reviewer sebaiknya cenderung menyetujui CL setelah CL tersebut jelas memperbaiki code health keseluruhan sistem yang sedang dikerjakan, meskipun CL itu belum sempurna.**

Inilah prinsip yang _paling utama_ di antara seluruh panduan code review.

Tentu saja, ada batasannya. Misalnya, jika CL menambahkan fitur yang tidak diinginkan reviewer dalam sistemnya, reviewer tentu dapat menolak memberi persetujuan meskipun kodenya dirancang dengan baik.

Hal penting di sini adalah bahwa tidak ada kode yang “sempurna”&mdash;yang ada hanyalah kode yang _lebih baik_. Reviewer sebaiknya tidak menuntut penulis memoles setiap detail kecil dalam CL sebelum menyetujuinya. Sebaliknya, reviewer sebaiknya menyeimbangkan kebutuhan untuk terus maju dengan pentingnya perubahan yang mereka sarankan. Alih-alih mengejar kesempurnaan, reviewer sebaiknya mengejar _perbaikan berkelanjutan_. CL yang secara keseluruhan meningkatkan kemudahan pemeliharaan, keterbacaan, dan kemudahan memahami sistem tidak seharusnya tertunda berhari-hari atau berminggu-minggu hanya karena belum “sempurna”.

Reviewer sebaiknya _selalu_ merasa leluasa berkomentar bahwa sesuatu masih bisa diperbaiki. Namun, jika hal itu tidak terlalu penting, awali komentar dengan penanda seperti "Nit: " agar penulis tahu bahwa itu hanya penyempurnaan kecil yang boleh diabaikan.

Catatan: Tidak ada bagian dalam dokumen ini yang membenarkan memasukkan CL yang jelas-jelas _memperburuk_ code health sistem secara keseluruhan. Satu-satunya keadaan ketika Anda akan melakukan hal tersebut adalah dalam [keadaan darurat](../emergencies.md).

<a id="mentoring"></a>

## Mentoring

Code review dapat berperan penting dalam mengajarkan hal baru kepada developer tentang bahasa pemrograman, framework, atau prinsip umum desain software. Memberikan komentar yang membantu developer mempelajari hal baru selalu diperbolehkan. Berbagi pengetahuan merupakan bagian dari memperbaiki code health sistem dari waktu ke waktu. Namun, jika komentar Anda murni untuk pembelajaran dan tidak penting untuk memenuhi standar dalam dokumen ini, awali dengan "Nit: " atau tandai dengan cara lain bahwa penulis tidak wajib menanganinya dalam CL ini.

## Prinsip {#principles}

* Fakta teknis dan data mengungguli opini serta preferensi pribadi.

* Untuk urusan style, [style guide](http://google.github.io/styleguide/) adalah acuan mutlak. Hal yang murni berkaitan dengan style, seperti whitespace, tetapi tidak diatur dalam style guide merupakan preferensi pribadi. Style sebaiknya konsisten dengan kode yang sudah ada. Jika belum ada style sebelumnya, terima pilihan penulis.

* **Aspek desain software hampir tidak pernah sekadar persoalan style atau preferensi pribadi.** Aspek tersebut bertumpu pada prinsip-prinsip dasar dan sebaiknya dinilai berdasarkan prinsip itu, bukan semata-mata opini pribadi. Terkadang, ada beberapa pilihan yang valid. Jika penulis dapat menunjukkan, baik melalui data maupun prinsip engineering yang kuat, bahwa beberapa pendekatan sama-sama valid, reviewer sebaiknya menerima preferensi penulis. Jika tidak, pilihan ditentukan oleh prinsip standar desain software.

* Jika tidak ada aturan lain yang berlaku, reviewer boleh meminta penulis konsisten dengan codebase saat ini, selama hal itu tidak memperburuk code health sistem secara keseluruhan.

## Menyelesaikan Konflik {#conflicts}

Dalam setiap konflik code review, langkah pertama sebaiknya selalu berupa upaya developer dan reviewer mencapai kesepakatan berdasarkan isi dokumen ini serta dokumen lain dalam [Panduan Penulis CL](../developer/index.md) dan [Panduan Reviewer](index.md) ini.

Jika kesepakatan sangat sulit dicapai, pertemuan tatap muka atau konferensi video antara reviewer dan penulis dapat membantu, alih-alih hanya berusaha menyelesaikan konflik lewat komentar code review. Namun, jika melakukannya, pastikan hasil diskusi dicatat sebagai komentar pada CL agar dapat dibaca kemudian.

Jika itu belum menyelesaikan persoalan, cara yang paling umum adalah melakukan eskalasi. Biasanya, eskalasi dilakukan melalui diskusi tim yang lebih luas, meminta pertimbangan Technical Lead, meminta keputusan maintainer kode, atau meminta bantuan Engineering Manager. **Jangan membiarkan CL terbengkalai karena penulis dan reviewer tidak bisa sepakat.**

Berikutnya: [Hal yang Perlu Diperiksa dalam Code Review](looking-for.md)
