class AVLNode:
    def __init__(self, key):
        self.key = key      # ключ узла
        self.left = None    # левый ребенок
        self.right = None   # правый ребенок
        self.height = 1     # высота поддерева


class AVLTree:
    def __init__(self):
        self.root = None    # корень дерева

    def _h(self, n):
        return n.height if n else 0   # высота узла (0 для None)

    def _bal(self, n):
        return self._h(n.left) - self._h(n.right) if n else 0  # баланс-фактор

    def _upd(self, n):
        n.height = 1 + max(self._h(n.left), self._h(n.right))  # обновить высоту

    def _rotR(self, y):     # правый поворот
        x = y.left
        y.left = x.right
        x.right = y
        self._upd(y)
        self._upd(x)
        return x

    def _rotL(self, x):     # левый поворот
        y = x.right
        x.right = y.left
        y.left = x
        self._upd(x)
        self._upd(y)
        return y

    def insert(self, key):
        self.root = self._ins(self.root, key)

    def _ins(self, n, key):
        if not n:
            return AVLNode(key)
        if key < n.key:
            n.left = self._ins(n.left, key)
        elif key > n.key:
            n.right = self._ins(n.right, key)
        else:
            return n   # дубликат — пропускаем

        self._upd(n)
        b = self._bal(n)

        # LL — правый поворот
        if b > 1 and key < n.left.key:
            return self._rotR(n)
        # RR — левый поворот
        if b < -1 and key > n.right.key:
            return self._rotL(n)
        # LR — левый, затем правый
        if b > 1 and key > n.left.key:
            n.left = self._rotL(n.left)
            return self._rotR(n)
        # RL — правый, затем левый
        if b < -1 and key < n.right.key:
            n.right = self._rotR(n.right)
            return self._rotL(n)
        return n

    def delete(self, key):
        self.root = self._del(self.root, key)

    def _del(self, n, key):
        if not n:
            return n
        if key < n.key:
            n.left = self._del(n.left, key)
        elif key > n.key:
            n.right = self._del(n.right, key)
        else:
            # узел найден — 3 случая
            if not n.left:
                return n.right
            elif not n.right:
                return n.left
            # 2 ребенка — ищем минимум в правом поддереве
            t = self._min(n.right)
            n.key = t.key
            n.right = self._del(n.right, t.key)

        if not n:
            return n
        self._upd(n)
        b = self._bal(n)

        # балансировка после удаления (те же 4 случая)
        if b > 1 and self._bal(n.left) >= 0:
            return self._rotR(n)
        if b > 1 and self._bal(n.left) < 0:
            n.left = self._rotL(n.left)
            return self._rotR(n)
        if b < -1 and self._bal(n.right) <= 0:
            return self._rotL(n)
        if b < -1 and self._bal(n.right) > 0:
            n.right = self._rotR(n.right)
            return self._rotL(n)
        return n

    def _min(self, n):
        while n.left:
            n = n.left
        return n

    def inorder(self):
        r = []
        self._in(self.root, r)
        return r

    def _in(self, n, r):
        if n:
            self._in(n.left, r)
            r.append(n.key)
            self._in(n.right, r)


if __name__ == "__main__":
    t = AVLTree()
    for v in [30, 20, 40, 10, 25, 35, 50, 5, 15]:
        t.insert(v)
    print(t.inorder())
    t.delete(20)
    t.delete(30)
    print(t.inorder())