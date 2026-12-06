"""مولّد تلقائياً — مكتبة mne_bids لـ APL.

مكتبة mne_bids للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mne_bids، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MNE_BIDS_FUNCS = {
    "من_بيدس_إحصاءات_عدد_يفينتس": "mne_bids.stats.count_events",
    "من_بيدس_إعداد_يمج_كورد_فراميس": "mne_bids.config.EmgCoordFrames",
    "من_بيدس_اقرأ_اقرأ_راو_بيدس": "mne_bids.read.read_raw_bids",
    "من_بيدس_اقرأ_اقرأ_يبوتشس_بيدس": "mne_bids.read.read_epochs_bids",
    "من_بيدس_اقرأ_جلب_رأس_مري_ترانس": "mne_bids.read.get_head_mri_trans",
    "من_بيدس_اقرأ_يفينتس_ملف_إلى_انوتاتيون_كوارجس": "mne_bids.read.events_file_to_annotation_kwargs",
    "من_بيدس_اكتب_اكتب_انات": "mne_bids.write.write_anat",
    "من_بيدس_اكتب_اكتب_راو_بيدس": "mne_bids.write.write_raw_bids",
    "من_بيدس_اكتب_اكتب_ميج_كاليبراتيون": "mne_bids.write.write_meg_calibration",
    "من_بيدس_اكتب_اكتب_ميج_كروستالك": "mne_bids.write.write_meg_crosstalk",
    "من_بيدس_اكتب_انونيميز_داتاسيت": "mne_bids.write.anonymize_dataset",
    "من_بيدس_اكتب_جلب_انات_لاندماركس": "mne_bids.write.get_anat_landmarks",
    "من_بيدس_اكتب_مارك_تشانيلس": "mne_bids.write.mark_channels",
    "من_بيدس_اكتب_ماك_داتاسيت_ديسكريبتيون": "mne_bids.write.make_dataset_description",
    "من_بيدس_بيك_كويل_نوع": "mne_bids.pick.coil_type",
    "من_بيدس_ديج_تيمبلات_إلى_رأس": "mne_bids.dig.template_to_head",
    "من_بيدس_ديج_كونفيرت_مونتاج_إلى_راس": "mne_bids.dig.convert_montage_to_ras",
    "من_بيدس_ديج_كونفيرت_مونتاج_إلى_مري": "mne_bids.dig.convert_montage_to_mri",
    "من_بيدس_سيديكار_وبداتيس_حدّث_انات_لاندماركس": "mne_bids.sidecar_updates.update_anat_landmarks",
    "من_بيدس_سيديكار_وبداتيس_حدّث_سيديكار_جسون": "mne_bids.sidecar_updates.update_sidecar_json",
    "من_بيدس_فيسيو_يتراكينج_اكتب_يتراك_كاليبراتيون": "mne_bids.physio.eyetracking.write_eyetrack_calibration",
    "من_بيدس_كوبيفيليس_كوبيفيل_بتي": "mne_bids.copyfiles.copyfile_bti",
    "من_بيدس_كوبيفيليس_كوبيفيل_برينفيسيون": "mne_bids.copyfiles.copyfile_brainvision",
    "من_بيدس_كوبيفيليس_كوبيفيل_كتف": "mne_bids.copyfiles.copyfile_ctf",
    "من_بيدس_كوبيفيليس_كوبيفيل_كيت": "mne_bids.copyfiles.copyfile_kit",
    "من_بيدس_كوبيفيليس_كوبيفيل_ميف": "mne_bids.copyfiles.copyfile_mef",
    "من_بيدس_كوبيفيليس_كوبيفيل_يجلاب": "mne_bids.copyfiles.copyfile_eeglab",
    "من_بيدس_كوبيفيليس_كوبيفيل_يدف": "mne_bids.copyfiles.copyfile_edf",
    "من_بيدس_كوماندس_شغّل_برينت_هيلب": "mne_bids.commands.run.print_help",
    "من_بيدس_كوماندس_شغّل_مين": "mne_bids.commands.run.main",
    "من_بيدس_كوماندس_من_بيدس_راو_إلى_بيدس_شغّل": "mne_bids.commands.mne_bids_raw_to_bids.run",
    "من_بيدس_كوماندس_من_بيدس_ريبورت_شغّل": "mne_bids.commands.mne_bids_report.run",
    "من_بيدس_كوماندس_من_بيدس_عدد_يفينتس_شغّل": "mne_bids.commands.mne_bids_count_events.run",
    "من_بيدس_كوماندس_من_بيدس_كاليبراتيون_إلى_بيدس_شغّل": "mne_bids.commands.mne_bids_calibration_to_bids.run",
    "من_بيدس_كوماندس_من_بيدس_كب_شغّل": "mne_bids.commands.mne_bids_cp.run",
    "من_بيدس_كوماندس_من_بيدس_كروستالك_إلى_بيدس_شغّل": "mne_bids.commands.mne_bids_crosstalk_to_bids.run",
    "من_بيدس_كوماندس_من_بيدس_مارك_تشانيلس_شغّل": "mne_bids.commands.mne_bids_mark_channels.run",
    "من_بيدس_كوماندس_من_بيدس_ينسبيكت_شغّل": "mne_bids.commands.mne_bids_inspect.run",
    "من_بيدس_مسار_BIDS_مسار": "mne_bids.path.BIDSPath",
    "من_بيدس_مسار_BIDS_مسار_انسخ": "mne_bids.path.BIDSPath.copy",
    "من_بيدس_مسار_BIDS_مسار_جد_ماتشينج_سيديكار": "mne_bids.path.BIDSPath.find_matching_sidecar",
    "من_بيدس_مسار_BIDS_مسار_جد_يمبتي_روم": "mne_bids.path.BIDSPath.find_empty_room",
    "من_بيدس_مسار_BIDS_مسار_جلب_يمبتي_روم_كانديداتيس": "mne_bids.path.BIDSPath.get_empty_room_candidates",
    "من_بيدس_مسار_BIDS_مسار_حدّث": "mne_bids.path.BIDSPath.update",
    "من_بيدس_مسار_BIDS_مسار_رم": "mne_bids.path.BIDSPath.rm",
    "من_بيدس_مسار_BIDS_مسار_طابق": "mne_bids.path.BIDSPath.match",
    "من_بيدس_مسار_BIDS_مسار_مكدير": "mne_bids.path.BIDSPath.mkdir",
    "من_بيدس_مسار_برينت_دير_تري": "mne_bids.path.print_dir_tree",
    "من_بيدس_مسار_جد_ماتشينج_باثس": "mne_bids.path.find_matching_paths",
    "من_بيدس_مسار_جلب_بيدس_مسار_فروم_فنام": "mne_bids.path.get_bids_path_from_fname",
    "من_بيدس_مسار_جلب_داتاتيبيس": "mne_bids.path.get_datatypes",
    "من_بيدس_مسار_جلب_ينتيتي_فالس": "mne_bids.path.get_entity_vals",
    "من_بيدس_مسار_جلب_ينتيتيس_فروم_فنام": "mne_bids.path.get_entities_from_fname",
    "من_بيدس_مسار_سيرتش_فولدير_فور_نص": "mne_bids.path.search_folder_for_text",
    "من_بيدس_وتيلس_جلب_انونيميزاتيون_ديسباك": "mne_bids.utils.get_anonymization_daysback",
    "من_بيدس_وتيلس_وارن": "mne_bids.utils.warn",
    "من_بيدس_ينسبيكت_ينسبيكت_داتاسيت": "mne_bids.inspect.inspect_dataset",
}

MNE_BIDS_CONSTS = {
    "من_بيدس_إعداد_BIDS_فيرسيون": "mne_bids.config.BIDS_VERSION",
    "من_بيدس_إعداد_DOI": "mne_bids.config.DOI",
    "من_بيدس_إعداد_PYBV_فيرسيون": "mne_bids.config.PYBV_VERSION",
    "من_بيدس_إعداد_كوريريدير_فيرسيون": "mne_bids.config.CURRYREADER_VERSION",
    "من_بيدس_إعداد_يجلابيو_فيرسيون": "mne_bids.config.EEGLABIO_VERSION",
    "من_بيدس_اكتب_BIDS_فيرسيون": "mne_bids.write.BIDS_VERSION",
    "من_بيدس_اكتب_PYBV_فيرسيون": "mne_bids.write.PYBV_VERSION",
}

IMPORT_MODULES = ['mne_bids', 'mne_bids.commands.mne_bids_calibration_to_bids', 'mne_bids.commands.mne_bids_count_events', 'mne_bids.commands.mne_bids_cp', 'mne_bids.commands.mne_bids_crosstalk_to_bids', 'mne_bids.commands.mne_bids_inspect', 'mne_bids.commands.mne_bids_mark_channels', 'mne_bids.commands.mne_bids_raw_to_bids', 'mne_bids.commands.mne_bids_report', 'mne_bids.commands.run', 'mne_bids.config', 'mne_bids.copyfiles', 'mne_bids.dig', 'mne_bids.inspect', 'mne_bids.path', 'mne_bids.physio.eyetracking', 'mne_bids.pick', 'mne_bids.read', 'mne_bids.sidecar_updates', 'mne_bids.stats', 'mne_bids.utils', 'mne_bids.write']
IMPORT_CHECK = r"(?<![\w.])(?:mne_bids)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MNE_BIDS_HELP = [
    "# mne_bids - مكتبة mne_bids للغة APL",
]

_MNE_BIDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mne_bids_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MNE_BIDS_CONSTS:
        return MNE_BIDS_CONSTS[word]
    if word in MNE_BIDS_FUNCS:
        return MNE_BIDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MNE_BIDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MNE_BIDS_TOKEN.sub(_mne_bids_replace, text)
