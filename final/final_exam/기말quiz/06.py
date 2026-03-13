# 트리 순회 백준1991
def preorder(node):
    if node == '.':
        return
    print(node, end='')
    preorder(tree[node][0])
    preorder(tree[node][1])

def inorder(node):
    if node == '.':
        return
    inorder(tree[node][0])
    print(node, end='')
    inorder(tree[node][1])

def postorder(node):
    if node == '.':
        return
    postorder(tree[node][0])
    postorder(tree[node][1])
    print(node, end='')


tree = {}

tree['A'] = ['B', 'C']
tree['B'] = ['D', '.']
tree['D'] = ['.', '.']
tree['C'] = ['E', 'F']
tree['E'] = ['.', '.']
tree['F'] = ['.', 'G']
tree['G'] = ['.', '.']

preorder('A')
print()
inorder('A')
print()
postorder('A')