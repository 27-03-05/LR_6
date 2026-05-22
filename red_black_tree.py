RED, BLACK = True, False   # цвета узлов


class RBNode:
    def __init__(self, key, color=RED):
        self.key = key
        self.color = color    # RED или BLACK
        self.left = None
        self.right = None
        self.parent = None    # ссылка на родителя


class RedBlackTree:
    def __init__(self):
        self.NIL = RBNode(0, BLACK)   # фиктивный лист (всегда черный)
        self.NIL.left = self.NIL.right = self.NIL.parent = self.NIL
        self.root = self.NIL

    def _rotL(self, x):     # левый поворот
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _rotR(self, y):     # правый поворот
        x = y.left
        y.left = x.right
        if x.right != self.NIL:
            x.right.parent = y
        x.parent = y.parent
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

    def _trans(self, u, v):   # заменить поддерево u на v
        if u.parent == self.NIL:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def _min(self, n):
        while n.left != self.NIL:
            n = n.left
        return n

    def insert(self, key):
        z = RBNode(key)
        z.left = z.right = z.parent = self.NIL
        p = self.NIL
        c = self.root
        # обычная вставка в BST
        while c != self.NIL:
            p = c
            c = c.left if key < c.key else c.right
        z.parent = p
        if p == self.NIL:
            self.root = z
        elif key < p.key:
            p.left = z
        else:
            p.right = z
        self._fixI(z)   # восстановить свойства

    def _fixI(self, z):
        # пока родитель красный — нарушено свойство 4
        while z.parent.color == RED:
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right   # дядя
                if y.color == RED:
                    # случай 1: дядя красный — перекрашиваем
                    z.parent.color = BLACK
                    y.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    # случай 2: z — правый ребенок
                    if z == z.parent.right:
                        z = z.parent
                        self._rotL(z)
                    # случай 3: z — левый ребенок
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self._rotR(z.parent.parent)
            else:
                # симметрично для правой стороны
                y = z.parent.parent.left
                if y.color == RED:
                    z.parent.color = BLACK
                    y.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self._rotR(z)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self._rotL(z.parent.parent)
        self.root.color = BLACK   # корень всегда черный

    def delete(self, key):
        # найти узел
        z = self.root
        while z != self.NIL and z.key != key:
            z = z.left if key < z.key else z.right
        if z == self.NIL:
            return

        y = z
        yc = y.color
        if z.left == self.NIL:
            x = z.right
            self._trans(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._trans(z, z.left)
        else:
            # 2 ребенка — ищем successor
            y = self._min(z.right)
            yc = y.color
            x = y.right
            if y.parent == z:
                x.parent = y
            else:
                self._trans(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._trans(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        if yc == BLACK:
            self._fixD(x)   # восстановить черную высоту

    def _fixD(self, x):
        # x имеет "дополнительный" черный цвет
        while x != self.root and x.color == BLACK:
            if x == x.parent.left:
                w = x.parent.right   # брат
                if w.color == RED:
                    # случай 1: брат красный
                    w.color = BLACK
                    x.parent.color = RED
                    self._rotL(x.parent)
                    w = x.parent.right
                if w.left.color == BLACK and w.right.color == BLACK:
                    # случай 2: оба племянника черные
                    w.color = RED
                    x = x.parent
                else:
                    if w.right.color == BLACK:
                        # случай 3: левый племянник красный
                        w.left.color = BLACK
                        w.color = RED
                        self._rotR(w)
                        w = x.parent.right
                    # случай 4: правый племянник красный
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.right.color = BLACK
                    self._rotL(x.parent)
                    x = self.root
            else:
                # симметрично
                w = x.parent.left
                if w.color == RED:
                    w.color = BLACK
                    x.parent.color = RED
                    self._rotR(x.parent)
                    w = x.parent.left
                if w.right.color == BLACK and w.left.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.left.color == BLACK:
                        w.right.color = BLACK
                        w.color = RED
                        self._rotL(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.left.color = BLACK
                    self._rotR(x.parent)
                    x = self.root
        x.color = BLACK

    def inorder(self):
        r = []
        self._in(self.root, r)
        return r

    def _in(self, n, r):
        if n != self.NIL:
            self._in(n.left, r)
            r.append(n.key)
            self._in(n.right, r)


if __name__ == "__main__":
    t = RedBlackTree()
    for v in [30, 20, 40, 10, 25, 35, 50, 5, 15]:
        t.insert(v)
    print(t.inorder())
    t.delete(20)
    t.delete(30)
    print(t.inorder())