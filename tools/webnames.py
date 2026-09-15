# -*- coding: utf-8 -*-
"""
images-web/ 里的文件夹名映射（make-web-images.py 和 wire-detail-images.py 共用）。

为什么要改名：macOS 把「プ」「が」这类浊音字符拆成两个字符存（NFD），
网页里写的是合在一起的一个字符（NFC）。Mac 本地两种写法都能打开，
但 GitHub Pages 这类服务器会当成两个不同的名字，图就 404。
所以含浊音假名的文件夹，在 images-web/ 里换成纯英文名；images/ 里的原图文件夹名不动。
以后新建了含「が ぎ ぐ げ ご ば ぱ プ ゾ」等字的文件夹，也在这里加一行。
"""
import unicodedata
nfc = lambda x: unicodedata.normalize('NFC', x)

WEB_NAME = {
    nfc('根津プロジェクト'): 'nezu-project',
    nfc('つながる楽しい楽市'): 'tsunagaru-rakuichi',
}

def web_folder(name):
    return WEB_NAME.get(nfc(name), nfc(name))

def web_rel(rel):
    parts = nfc(rel).split('/')
    parts[0] = web_folder(parts[0])
    return '/'.join(parts)
