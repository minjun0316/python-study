import math

class BTreeNode:
    def __init__(self, t, leaf=False):
        self.t = t                # 최소 차수
        self.keys = []            # 키 배열
        self.children = []        # 자식 포인터 배열
        self.leaf = leaf          # 리프 여부

    def __str__(self):
        return str(self.keys)


class BTree:
    def __init__(self, t=2):   # 차수 m = 2t
        self.t = t
        self.root = BTreeNode(t, True)

    # ------------------------------
    # 검색
    # ------------------------------
    def search(self, k, node=None):
        if node is None:
            node = self.root

        i = 0
        while i < len(node.keys) and k > node.keys[i]:
            i += 1

        if i < len(node.keys) and k == node.keys[i]:
            return node, i  # (node, index)

        if node.leaf:
            return None

        return self.search(k, node.children[i])

    # ------------------------------
    # 내부 노드 분할 (overflow 처리)
    # ------------------------------
    def split_child(self, parent, i):
        t = self.t
        child = parent.children[i]

        new_node = BTreeNode(t, child.leaf)
        parent.keys.insert(i, child.keys[t - 1])
        parent.children.insert(i + 1, new_node)

        # 오른쪽 노드에 키/자식 이동
        new_node.keys = child.keys[t:]
        child.keys = child.keys[:t - 1]

        if not child.leaf:
            new_node.children = child.children[t:]
            child.children = child.children[:t]

    # ------------------------------
    # 삽입
    # ------------------------------
    def insert(self, k):
        root = self.root
        if len(root.keys) == 2 * self.t - 1:  # full
            new_root = BTreeNode(self.t, False)
            new_root.children.append(self.root)
            self.split_child(new_root, 0)
            self.root = new_root

        self._insert_nonfull(self.root, k)

    def _insert_nonfull(self, node, k):
        i = len(node.keys) - 1

        if node.leaf:
            node.keys.append(None)
            while i >= 0 and k < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = k
        else:
            while i >= 0 and k < node.keys[i]:
                i -= 1
            i += 1

            if len(node.children[i].keys) == 2 * self.t - 1:
                self.split_child(node, i)
                if k > node.keys[i]:
                    i += 1

            self._insert_nonfull(node.children[i], k)

    # ------------------------------
    # 삭제 (underflow 포함)
    # ------------------------------
    def delete(self, k):
        self._delete(self.root, k)

        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]

    def _delete(self, node, k):
        t = self.t

        # 1. 노드에 키가 있는 경우
        if k in node.keys:
            idx = node.keys.index(k)

            # Case 1: leaf node
            if node.leaf:
                node.keys.pop(idx)
                return

            # Case 2: internal node
            # Left child has >= t keys
            if len(node.children[idx].keys) >= t:
                pred = self._get_pred(node, idx)
                node.keys[idx] = pred
                self._delete(node.children[idx], pred)

            # Right child has >= t keys
            elif len(node.children[idx + 1].keys) >= t:
                succ = self._get_succ(node, idx)
                node.keys[idx] = succ
                self._delete(node.children[idx + 1], succ)

            else:
                # merge children
                self._merge(node, idx)
                self._delete(node.children[idx], k)

        else:
            # 2. 노드에 키가 없는 경우
            i = 0
            while i < len(node.keys) and k > node.keys[i]:
                i += 1

            # child i에 key가 존재해야 한다
            if node.children[i].leaf and k not in node.children[i].keys:
                return  # 트리에 없음

            # underflow 방지
            if len(node.children[i].keys) == t - 1:
                self._fix_child(node, i)

            self._delete(node.children[i], k)

    # ------------------------------
    # predecessor / successor
    # ------------------------------
    def _get_pred(self, node, idx):
        cur = node.children[idx]
        while not cur.leaf:
            cur = cur.children[-1]
        return cur.keys[-1]

    def _get_succ(self, node, idx):
        cur = node.children[idx + 1]
        while not cur.leaf:
            cur = cur.children[0]
        return cur.keys[0]

    # ------------------------------
    # merge
    # ------------------------------
    def _merge(self, node, idx):
        child = node.children[idx]
        sibling = node.children[idx + 1]

        child.keys.append(node.keys[idx])
        child.keys.extend(sibling.keys)

        if not child.leaf:
            child.children.extend(sibling.children)

        node.keys.pop(idx)
        node.children.pop(idx + 1)

    # ------------------------------
    # underflow fix (borrow or merge)
    # ------------------------------
    def _fix_child(self, node, i):
        t = self.t

        # Left sibling borrow
        if i > 0 and len(node.children[i - 1].keys) >= t:
            left_sibling = node.children[i - 1]
            node.children[i].keys.insert(0, node.keys[i - 1])
            node.keys[i - 1] = left_sibling.keys.pop()
            if not left_sibling.leaf:
                node.children[i].children.insert(0, left_sibling.children.pop())

        # Right sibling borrow
        elif i < len(node.children) - 1 and len(node.children[i + 1].keys) >= t:
            right_sibling = node.children[i + 1]
            node.children[i].keys.append(node.keys[i])
            node.keys[i] = right_sibling.keys.pop(0)
            if not right_sibling.leaf:
                node.children[i].children.append(right_sibling.children.pop(0))

        # Merge
        else:
            if i < len(node.children) - 1:
                self._merge(node, i)
            else:
                self._merge(node, i - 1)

    # ------------------------------
    # 트리 출력
    # ------------------------------
    def print_tree(self, node=None, lvl=0):
        if node is None:
            node = self.root
        print("  " * lvl, node.keys)
        if not node.leaf:
            for child in node.children:
                self.print_tree(child, lvl + 1)