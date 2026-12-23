from dem_so_sanh import merge_dem, merge_sort_dem


def test_merge_dem_mot_ben_rong():
    assert merge_dem([], [1, 2]) == ([1, 2], 0)


def test_merge_dem_ben_trai_het_truoc():
    assert merge_dem([1, 2], [3, 4, 5]) == ([1, 2, 3, 4, 5], 2)


def test_merge_dem_ben_phai_het_truoc():
    assert merge_dem([3, 4, 5], [1, 2]) == ([1, 2, 3, 4, 5], 2)


def test_merge_dem_co_phan_tu_bang_nhau():
    assert merge_dem([1, 2, 2], [2, 2, 3]) == ([1, 2, 2, 2, 2, 3], 5)


def test_merge_sort_dem_5_chuyen():
    prices = [290, 250, 310, 250, 275]
    assert merge_sort_dem(prices) == ([250, 250, 275, 290, 310], 8)