from abc import ABC, abstractmethod

# ---------- Class A ----------
class A(ABC):
    def __init__(self):
        self.value = 10   # shared state

    @abstractmethod
    def foo(self):
        pass


# ---------- Class B ----------
class B(A):
    def foo(self):
        return f"B's foo, value = {self.value}"


# ---------- Class C ----------
class C(A):
    def foo(self):
        return f"C's foo, value = {self.value}"


# ---------- Class D ----------
class D(B, C):
    def __init__(self):
        A.__init__(self)  # manually ensure A is initialized only once

    def foo(self):
        # resolve ambiguity manually
        result_b = B.foo(self)
        result_c = C.foo(self)
        return f"D resolves -> [{result_b}] AND [{result_c}]"


# ---------- Runtime Polymorphism ----------
obj: A = D()
print(obj.foo())