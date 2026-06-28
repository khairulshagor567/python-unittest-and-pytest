from calculator import add,multiply,sub

def test_add():
    assert add(2,3) == 5

def test_multiply():
    assert multiply(3,5) == 15

def test_sub():
    assert sub(3,2) ==1     