# مكتبة mne_bids للغة APL

مكتبة mne_bids للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mne_bids`.

## التثبيت

```
عمار مكتبة تحميل mne_bids
```

أو من داخل مشروعك:

```apl
استورد mne_bids
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mne_bids`، فلازم تكون متسطبة:

```
pip install mne-bids
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 57، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `من_بيدس_إحصاءات_عدد_يفينتس` | `mne_bids.stats.count_events` | دالة |
| `من_بيدس_إعداد_يمج_كورد_فراميس` | `mne_bids.config.EmgCoordFrames` | دالة |
| `من_بيدس_اقرأ_اقرأ_راو_بيدس` | `mne_bids.read.read_raw_bids` | دالة |
| `من_بيدس_اقرأ_اقرأ_يبوتشس_بيدس` | `mne_bids.read.read_epochs_bids` | دالة |
| `من_بيدس_اقرأ_جلب_رأس_مري_ترانس` | `mne_bids.read.get_head_mri_trans` | دالة |
| `من_بيدس_اقرأ_يفينتس_ملف_إلى_انوتاتيون_كوارجس` | `mne_bids.read.events_file_to_annotation_kwargs` | دالة |
| `من_بيدس_اكتب_اكتب_انات` | `mne_bids.write.write_anat` | دالة |
| `من_بيدس_اكتب_اكتب_راو_بيدس` | `mne_bids.write.write_raw_bids` | دالة |
| `من_بيدس_اكتب_اكتب_ميج_كاليبراتيون` | `mne_bids.write.write_meg_calibration` | دالة |
| `من_بيدس_اكتب_اكتب_ميج_كروستالك` | `mne_bids.write.write_meg_crosstalk` | دالة |
| `من_بيدس_اكتب_انونيميز_داتاسيت` | `mne_bids.write.anonymize_dataset` | دالة |
| `من_بيدس_اكتب_جلب_انات_لاندماركس` | `mne_bids.write.get_anat_landmarks` | دالة |
| `من_بيدس_اكتب_مارك_تشانيلس` | `mne_bids.write.mark_channels` | دالة |
| `من_بيدس_اكتب_ماك_داتاسيت_ديسكريبتيون` | `mne_bids.write.make_dataset_description` | دالة |
| `من_بيدس_بيك_كويل_نوع` | `mne_bids.pick.coil_type` | دالة |
| `من_بيدس_ديج_تيمبلات_إلى_رأس` | `mne_bids.dig.template_to_head` | دالة |
| `من_بيدس_ديج_كونفيرت_مونتاج_إلى_راس` | `mne_bids.dig.convert_montage_to_ras` | دالة |
| `من_بيدس_ديج_كونفيرت_مونتاج_إلى_مري` | `mne_bids.dig.convert_montage_to_mri` | دالة |
| `من_بيدس_سيديكار_وبداتيس_حدّث_انات_لاندماركس` | `mne_bids.sidecar_updates.update_anat_landmarks` | دالة |
| `من_بيدس_سيديكار_وبداتيس_حدّث_سيديكار_جسون` | `mne_bids.sidecar_updates.update_sidecar_json` | دالة |
| `من_بيدس_فيسيو_يتراكينج_اكتب_يتراك_كاليبراتيون` | `mne_bids.physio.eyetracking.write_eyetrack_calibration` | دالة |
| `من_بيدس_كوبيفيليس_كوبيفيل_بتي` | `mne_bids.copyfiles.copyfile_bti` | دالة |
| `من_بيدس_كوبيفيليس_كوبيفيل_برينفيسيون` | `mne_bids.copyfiles.copyfile_brainvision` | دالة |
| `من_بيدس_كوبيفيليس_كوبيفيل_كتف` | `mne_bids.copyfiles.copyfile_ctf` | دالة |
| `من_بيدس_كوبيفيليس_كوبيفيل_كيت` | `mne_bids.copyfiles.copyfile_kit` | دالة |
| `من_بيدس_كوبيفيليس_كوبيفيل_ميف` | `mne_bids.copyfiles.copyfile_mef` | دالة |
| `من_بيدس_كوبيفيليس_كوبيفيل_يجلاب` | `mne_bids.copyfiles.copyfile_eeglab` | دالة |
| `من_بيدس_كوبيفيليس_كوبيفيل_يدف` | `mne_bids.copyfiles.copyfile_edf` | دالة |
| `من_بيدس_كوماندس_شغّل_برينت_هيلب` | `mne_bids.commands.run.print_help` | دالة |
| `من_بيدس_كوماندس_شغّل_مين` | `mne_bids.commands.run.main` | دالة |
| `من_بيدس_كوماندس_من_بيدس_راو_إلى_بيدس_شغّل` | `mne_bids.commands.mne_bids_raw_to_bids.run` | دالة |
| `من_بيدس_كوماندس_من_بيدس_ريبورت_شغّل` | `mne_bids.commands.mne_bids_report.run` | دالة |
| `من_بيدس_كوماندس_من_بيدس_عدد_يفينتس_شغّل` | `mne_bids.commands.mne_bids_count_events.run` | دالة |
| `من_بيدس_كوماندس_من_بيدس_كاليبراتيون_إلى_بيدس_شغّل` | `mne_bids.commands.mne_bids_calibration_to_bids.run` | دالة |
| `من_بيدس_كوماندس_من_بيدس_كب_شغّل` | `mne_bids.commands.mne_bids_cp.run` | دالة |
| `من_بيدس_كوماندس_من_بيدس_كروستالك_إلى_بيدس_شغّل` | `mne_bids.commands.mne_bids_crosstalk_to_bids.run` | دالة |
| `من_بيدس_كوماندس_من_بيدس_مارك_تشانيلس_شغّل` | `mne_bids.commands.mne_bids_mark_channels.run` | دالة |
| `من_بيدس_كوماندس_من_بيدس_ينسبيكت_شغّل` | `mne_bids.commands.mne_bids_inspect.run` | دالة |
| `من_بيدس_مسار_BIDS_مسار` | `mne_bids.path.BIDSPath` | دالة |
| `من_بيدس_مسار_BIDS_مسار_انسخ` | `mne_bids.path.BIDSPath.copy` | دالة |
| `من_بيدس_مسار_BIDS_مسار_جد_ماتشينج_سيديكار` | `mne_bids.path.BIDSPath.find_matching_sidecar` | دالة |
| `من_بيدس_مسار_BIDS_مسار_جد_يمبتي_روم` | `mne_bids.path.BIDSPath.find_empty_room` | دالة |
| `من_بيدس_مسار_BIDS_مسار_جلب_يمبتي_روم_كانديداتيس` | `mne_bids.path.BIDSPath.get_empty_room_candidates` | دالة |
| `من_بيدس_مسار_BIDS_مسار_حدّث` | `mne_bids.path.BIDSPath.update` | دالة |
| `من_بيدس_مسار_BIDS_مسار_رم` | `mne_bids.path.BIDSPath.rm` | دالة |
| `من_بيدس_مسار_BIDS_مسار_طابق` | `mne_bids.path.BIDSPath.match` | دالة |
| `من_بيدس_مسار_BIDS_مسار_مكدير` | `mne_bids.path.BIDSPath.mkdir` | دالة |
| `من_بيدس_مسار_برينت_دير_تري` | `mne_bids.path.print_dir_tree` | دالة |
| `من_بيدس_مسار_جد_ماتشينج_باثس` | `mne_bids.path.find_matching_paths` | دالة |
| `من_بيدس_مسار_جلب_بيدس_مسار_فروم_فنام` | `mne_bids.path.get_bids_path_from_fname` | دالة |
| `من_بيدس_مسار_جلب_داتاتيبيس` | `mne_bids.path.get_datatypes` | دالة |
| `من_بيدس_مسار_جلب_ينتيتي_فالس` | `mne_bids.path.get_entity_vals` | دالة |
| `من_بيدس_مسار_جلب_ينتيتيس_فروم_فنام` | `mne_bids.path.get_entities_from_fname` | دالة |
| `من_بيدس_مسار_سيرتش_فولدير_فور_نص` | `mne_bids.path.search_folder_for_text` | دالة |
| `من_بيدس_وتيلس_جلب_انونيميزاتيون_ديسباك` | `mne_bids.utils.get_anonymization_daysback` | دالة |
| `من_بيدس_وتيلس_وارن` | `mne_bids.utils.warn` | دالة |
| `من_بيدس_ينسبيكت_ينسبيكت_داتاسيت` | `mne_bids.inspect.inspect_dataset` | دالة |
| `من_بيدس_إعداد_BIDS_فيرسيون` | `mne_bids.config.BIDS_VERSION` | ثابت |
| `من_بيدس_إعداد_DOI` | `mne_bids.config.DOI` | ثابت |
| `من_بيدس_إعداد_PYBV_فيرسيون` | `mne_bids.config.PYBV_VERSION` | ثابت |
| `من_بيدس_إعداد_كوريريدير_فيرسيون` | `mne_bids.config.CURRYREADER_VERSION` | ثابت |
| `من_بيدس_إعداد_يجلابيو_فيرسيون` | `mne_bids.config.EEGLABIO_VERSION` | ثابت |
| `من_بيدس_اكتب_BIDS_فيرسيون` | `mne_bids.write.BIDS_VERSION` | ثابت |
| `من_بيدس_اكتب_PYBV_فيرسيون` | `mne_bids.write.PYBV_VERSION` | ثابت |
