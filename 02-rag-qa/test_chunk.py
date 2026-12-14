from chunk import chunk


# --- Step 1: no overlap. Make these four pass first. ---

def test_splits_into_equal_chunks():
    assert chunk("a b c d e f", size=3) == ["a b c", "d e f"]


def test_last_chunk_can_be_shorter():
    assert chunk("a b c d e", size=3) == ["a b c", "d e"]


def test_short_text_is_one_chunk():
    assert chunk("a b", size=3) == ["a b"]


def test_empty_text_gives_no_chunks():
    assert chunk("", size=3) == []


# --- Step 2: overlap. Then these two. ---

def test_overlap_repeats_the_last_word():
    assert chunk("a b c d e f", size=3, overlap=1) == ["a b c", "c d e", "e f"]


def test_no_leftover_chunk_that_only_repeats():
    # after "c d e" every word is already covered, so there is no third chunk "e"
    assert chunk("a b c d e", size=3, overlap=1) == ["a b c", "c d e"]
