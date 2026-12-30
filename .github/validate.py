######################################################################################################################################################
# ファイル   : validate.py
#
# ----------------------------------------------------------------------------------------------------------------------------------------------------
# 【修正履歴】
# V-001      : 2027/01/09                 Gamer-Iris   新規作成
#
######################################################################################################################################################

"""通信せずにコマンド集と参照先を点検する。"""
import os
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


README = Path("README.md").read_text("utf-8")
COMMANDS = [line.strip() for line in README.splitlines() if line.lstrip().startswith("/")]


######################################################################################################################################################
# check_secrets 関数
# 認証ファイルは開く前に拒否し、秘密の混入を値を出さずに調べる。
######################################################################################################################################################
def check_secrets(test):
    pattern = re.compile(
        r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|gh[pousr]_[\w]{30,}|github_pat_[\w]{30,}"
        r"|(?:AKIA|ASIA)[A-Z0-9]{16}|discord(?:app)?\.com/api/webhooks/\d+/[\w-]+"
        r"""|(?i:\b(?:\w*_)?(?:password|passwd|token|secret|api_?key)\b["']?[ \t]*[:=][ \t]*(?:["'][^"'\n]{6,}["']|[A-Za-z0-9_+/.-]{6,}))"""
    )
    for folder, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files:
            path = Path(folder, name)
            if path.is_symlink() or re.fullmatch(
                r"settings_secret\.ya?ml|\.env(?:\..*)?|id_(?:rsa|ecdsa|ed25519)|known_hosts|.*\.(?:pem|key|ppk|p12)",
                name, re.I
            ):
                test.fail(f"認証ファイルまたはリンク: {path}")
            if path.suffix.lower() != ".png" and pattern.search(path.read_text("utf-8", errors="replace")):
                test.fail(f"秘密の混入の疑い: {path}")


######################################################################################################################################################
# Documentsクラス
# コマンド集の引数、対象と参照先を検査する。
######################################################################################################################################################
class Documents(unittest.TestCase):
    ##################################################################################################################################################
    # test_secretsメソッド
    # 認証ファイルと秘密の混入を検査する。
    ##################################################################################################################################################
    def test_secrets(self):
        check_secrets(self)

    ##################################################################################################################################################
    # test_linksメソッド
    # リンクの形式とリポジトリ内の参照先を確認する。
    ##################################################################################################################################################
    def test_links(self):
        for path in Path(".").rglob("*.md"):
            source = path.read_text("utf-8")
            links = re.findall(r'\]\(([^)\n]*)\)|(?:href|src)="([^"\n]*)"', source)
            self.assertEqual(len(links), sum(source.count(part) for part in ("](", "href=", "src=")))
            for index, pair in enumerate(links):
                with self.subTest(file=path, index=index):
                    value = pair[0] or pair[1]
                    self.assertTrue(value and not re.search(r"\s|\\|%(?![a-fA-F0-9]{2})", value))
                    url = urlsplit(value)
                    if url.scheme or url.netloc:
                        self.assertTrue(url.scheme == "https")
                        self.assertTrue(re.fullmatch(r"(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}", url.netloc))
                    else:
                        target = (path.parent / unquote(url.path)).resolve() if url.path else path.resolve()
                        self.assertTrue(target.is_relative_to(Path.cwd()) and target.is_file())

    ##################################################################################################################################################
    # test_imageメソッド
    # ワールド選択画面の画像を確認する。
    ##################################################################################################################################################
    def test_image(self):
        image = "world-selection-menu-page.png"
        self.assertTrue(image in re.findall(r"!\[[^\]\n]*\]\(([^)\n]+)\)", README))
        self.assertTrue(Path(image).is_file())

    ##################################################################################################################################################
    # test_banメソッド
    # 接続禁止と解除の引数を照合する。
    ##################################################################################################################################################
    def test_ban(self):
        for command in (
            "/ban-ip IPアドレス 理由", "/banlist ips", "/pardon-ip IPアドレス",
            "/ban プレイヤー名 理由", "/pardon プレイヤー名",
            "/greetban プレイヤー名 BAN理由", "/greetunban プレイヤー名"
        ):
            with self.subTest(command=command):
                self.assertTrue(command in COMMANDS)
        self.assertFalse("/pardon-ip プレイヤー名" in COMMANDS)

    ##################################################################################################################################################
    # test_rolesメソッド
    # ロールの削除方法と権限名を確認する。
    ##################################################################################################################################################
    def test_roles(self):
        self.assertTrue("/greetrole del プレイヤー名" in COMMANDS)
        self.assertFalse("/greetrole del プレイヤー名 ロール番号" in COMMANDS)
        for action in ("greetban", "greetunban", "greetrole"):
            self.assertTrue("greetmate.command." + action in README)

    ##################################################################################################################################################
    # test_whitelistメソッド
    # 許可リストの操作を確認する。
    ##################################################################################################################################################
    def test_whitelist(self):
        for action in ("on", "off"):
            with self.subTest(action=action):
                self.assertTrue("/whitelist " + action in COMMANDS)

    ##################################################################################################################################################
    # test_equipmentメソッド
    # 装備品の個数とエンチャントの指定形式を照合する。
    ##################################################################################################################################################
    def test_equipment(self):
        items = [cmd for cmd in COMMANDS if cmd.startswith("/minecraft:give ")]
        self.assertEqual(len(items), 14)
        for index, item in enumerate(items):
            with self.subTest(index=index):
                self.assertTrue(re.fullmatch(r"/minecraft:give @p \w+\[enchantments=\{\w+:\d+(,\w+:\d+)*\}\]", item))

    ##################################################################################################################################################
    # test_worldsメソッド
    # Paperの版台帳への参照、ワールド名と操作例を照合する。
    ##################################################################################################################################################
    def test_worlds(self):
        self.assertIn("Paperの版は[Linuxの版台帳](https://github.com/Gamer-Iris/Linux/blob/main/platforms/settings/versions.lock.json)", README)
        self.assertNotRegex(README, r"Paper\s+\d+(?:\.\d+)+")
        for name in ("world", "resource", "resource_nether", "resource_the_end"):
            self.assertTrue(re.search(rf"\b{name}\b", README, re.ASCII))
        for command in (
            "./setup.sh apps", "./setup.sh resource-baseline", "./setup.sh refresh-resource",
            "./setup.sh restore-apps --run 識別子"
        ):
            with self.subTest(command=command):
                self.assertTrue(command in README)
        self.assertIsNone(re.search(r"/mv\s+create\s+resource", README))
        self.assertFalse("paper-world.yml" in README)
        self.assertEqual(COMMANDS.count("/mv list"), 2)

    ##################################################################################################################################################
    # test_optional_pluginsメソッド
    # 追加プラグインのコマンドと権限の表記を確認する。
    ##################################################################################################################################################
    def test_optional_plugins(self):
        for command in (
            "/mv create spawn normal --world-type flat", "/mv modify set allow-flight false",
            "/mv modify set gamemode adventure", "/mv entity-spawn-config modify spawn animal set spawn false",
            "/mv entity-spawn-config modify spawn monster set spawn false",
            "/mvinv add-worlds default resource,resource_nether,resource_the_end",
            "/rg define リージョン名"
        ):
            self.assertTrue(command in COMMANDS)
        for prefix, count in (
            ("/mvp wand", 3), ("/mvp create ", 4), ("/mvp select ", 4),
            ("/mvp modify destination p:", 4)
        ):
            self.assertEqual(sum(cmd.startswith(prefix) for cmd in COMMANDS), count)
        for action in ("enable", "disable", "reload"):
            self.assertTrue("plugman." + action in README)
        for expansion in ("Player", "Server", "Bungee"):
            self.assertTrue("/papi ecloud download " + expansion in COMMANDS)
        self.assertIsNone(re.search(r"(?:action|a)[:：][＋－]", README))
        for action in ("block", "container", "inventory", "item", "session"):
            for sign in ("+", "-"):
                self.assertTrue(f"a:{sign}{action} " in README)


if __name__ == "__main__":
    unittest.main()
