class NodeProduk:
    __slots__ = (
        "key",
        "kategori_utama",
        "sub_kategori",
        "title",
        "price",
        "rating",
        "left",
        "right",
    )

    def __init__(self, key, kategori_utama, sub_kategori, title, price, rating):
        self.key = key
        self.kategori_utama = kategori_utama
        self.sub_kategori = sub_kategori
        self.title = title
        self.price = price
        self.rating = rating
        self.left = None
        self.right = None


class PohonBinerKategori:
    def __init__(self):
        self.root = None

    def bangun_dari_dataframe(self, df_sub):
        self.root = None
        for idx, row in enumerate(df_sub.itertuples(index=False)):
            kunci = (
                str(row.kategori_utama).lower(),
                str(row.sub_kategori).lower(),
                str(row.title).lower(),
                idx,
            )
            node_baru = NodeProduk(
                key=kunci,
                kategori_utama=str(row.kategori_utama),
                sub_kategori=str(row.sub_kategori),
                title=str(row.title),
                price=float(row.harga_num),
                rating=float(row.rating_num),
            )
            if self.root is None:
                self.root = node_baru
                continue

            curr = self.root
            while True:
                if kunci < curr.key:
                    if curr.left is None:
                        curr.left = node_baru
                        break
                    curr = curr.left
                else:
                    if curr.right is None:
                        curr.right = node_baru
                        break
                    curr = curr.right

    @staticmethod
    def _format_node(node):
        return (
            node.kategori_utama,
            node.sub_kategori,
            node.title,
            node.price,
            node.rating,
        )

    def traversal_iteratif(self, jenis, log=None):
        hasil = []
        if self.root is None:
            return hasil

        if jenis == "Preorder":
            stack = [(self.root, 1)]
            while stack:
                node, kedalaman = stack.pop()
                if log is not None:
                    log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
                hasil.append(self._format_node(node))
                if node.right is not None:
                    stack.append((node.right, kedalaman + 1))
                if node.left is not None:
                    stack.append((node.left, kedalaman + 1))
        elif jenis == "Inorder":
            stack, curr, kedalaman = [], self.root, 1
            while curr is not None or stack:
                while curr is not None:
                    stack.append((curr, kedalaman))
                    curr = curr.left
                    kedalaman += 1
                curr, kedalaman = stack.pop()
                if log is not None:
                    log.append((kedalaman, curr.kategori_utama, curr.sub_kategori, curr.title[:45]))
                hasil.append(self._format_node(curr))
                curr = curr.right
                kedalaman += 1
        elif jenis == "Postorder":
            stack1, stack2 = [(self.root, 1)], []
            while stack1:
                node, kedalaman = stack1.pop()
                stack2.append((node, kedalaman))
                if node.left is not None:
                    stack1.append((node.left, kedalaman + 1))
                if node.right is not None:
                    stack1.append((node.right, kedalaman + 1))
            while stack2:
                node, kedalaman = stack2.pop()
                if log is not None:
                    log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
                hasil.append(self._format_node(node))
        return hasil

    def traversal_rekursif(self, jenis, log=None):
        hasil = []

        def _pre(node, kedalaman):
            if node is None:
                return
            if log is not None:
                log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
            hasil.append(self._format_node(node))
            _pre(node.left, kedalaman + 1)
            _pre(node.right, kedalaman + 1)

        def _in(node, kedalaman):
            if node is None:
                return
            _in(node.left, kedalaman + 1)
            if log is not None:
                log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
            hasil.append(self._format_node(node))
            _in(node.right, kedalaman + 1)

        def _post(node, kedalaman):
            if node is None:
                return
            _post(node.left, kedalaman + 1)
            _post(node.right, kedalaman + 1)
            if log is not None:
                log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
            hasil.append(self._format_node(node))

        if jenis == "Preorder":
            _pre(self.root, 1)
        elif jenis == "Inorder":
            _in(self.root, 1)
        elif jenis == "Postorder":
            _post(self.root, 1)
        return hasil
