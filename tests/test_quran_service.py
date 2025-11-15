from app.services.quran_service import complete_aya

def test_complete_existing():
    res = complete_aya('الْحَمْدُ')
    assert res is not None
    assert 'الْحَمْدُ' in res['text']

def test_complete_nonexistent():
    res = complete_aya('نص غير موجود')
    assert res is None
