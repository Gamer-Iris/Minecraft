**コマンド集**
---
Paperの版は[Linuxの版台帳](https://github.com/Gamer-Iris/Linux/blob/main/platforms/settings/versions.lock.json)に従い、「追加」は該当pluginがある場合だけ使います。<br>
構築・復元・管理者の追加はLinuxの手順書を優先し、この一覧だけで管理設定を変えません。

**【minecraft.gamer-iris.com の接続先】**<br>
![サーバー一覧のアイコンと歓迎メッセージ](world-selection-menu-page.png)<br>
| 接続する版 | 接続先 |
|---|---|
| Java版 | minecraft.gamer-iris.com |
| 統合版 | be-minecraft.gamer-iris.com |

別の環境では、運営者が案内する接続先を使ってください。

<details><summary>サーバーコントロール操作</summary>

管理コマンドは権限を持つ人だけが実行します。

- サーバー1移動<br>
  ```
  /server server1
  ```
- サーバー2移動<br>
  ```
  /server server2
  ```
- 時間変更<br>
  ```
  /time set day
  ```
- 天気変更<br>
  ```
  /weather clear
  ```
- ゲームモード変更<br>
  ```
  /gamemode survival @p
  /gamemode creative @p
  /gamemode spectator @p
  ```
- ホワイトリスト操作<br>
  入場者や管理者を恒久的に追加・解除する場合は[Linuxの運用手順](https://github.com/Gamer-Iris/Linux/blob/main/docs/operations.md#入場者と管理者を恒久的に外す)で設定も変更します。<br>
  ゲーム内で外しただけでは、次の設定反映で戻ることがあります。
  - ホワイトリスト有効化（再起動不要）<br>
    ```
    /whitelist on
    ```
  - ホワイトリスト無効化（再起動不要）<br>
    ```
    /whitelist off
    ```
  - ホワイトリスト取得<br>
    ```
    /whitelist list
    ```
  - プレイヤー追加<br>
    ```
    /whitelist add プレイヤー名
    ```
  - プレイヤー削除<br>
    ```
    /whitelist remove プレイヤー名
    ```
  - リロード<br>
    ```
    /whitelist reload
    ```
- BAN操作<br>
  - BANリスト取得<br>
    ```
    /banlist
    ```
  - IP単位の登録・解除（同じIPを使う全員が対象）<br>
    登録は接続中のプレイヤー名でも可能です。<br>
    解除には一覧のIPアドレスを使います。<br>
    ```
    /ban-ip IPアドレス 理由
    /banlist ips
    /pardon-ip IPアドレス
    ```
  - プレイヤー単位の入場禁止・解除<br>
    ```
    /ban プレイヤー名 理由
    /pardon プレイヤー名
    ```
    GreetMateの`/greetban`と`/greetunban`は独自DBのUUIDを登録・解除します。<br>
    PaperのBAN一覧は変更しません。<br>
    GreetMateでBANするとロールの登録が削除され、解除しても元のロールは戻りません。<br>
- <a href="https://docs.coreprotect.net/commands/">CoreProtect</a>操作（追加）<br>
  - ログ調査コマンド<br>
    ```
    /co inspect
    ```
  - ログ詳細調査コマンド<br>
    ```
    /co lookup <パラメーター>
    ```
  - ロールバックコマンド<br>
    ```
    /co rollback <パラメーター>
    ```
  - 各パラメータ内容<br>
    ```
    a:<行動>
      ∟a:block - ブロックの破壊 / 設置
      ∟a:+block - ブロックの設置
      ∟a:-block - ブロックの破壊
      ∟a:container - チェストやかまどなどへのアイテムを追加 / 取る
      ∟a:+container - チェストやかまどなどへのアイテムの追加
      ∟a:-container - チェストやかまどからアイテムを取る
      ∟a:item - アイテムの取得 / ドロップ等
      ∟a:+item - アイテムの取得 / 取り出し
      ∟a:-item - アイテムのドロップ / 格納等
      ∟a:inventory - インベントリへのアイテムの追加 / 取り出し
      ∟a:+inventory - インベントリへのアイテムの追加
      ∟a:-inventory - インベントリからのアイテムの取り出し
      ∟a:session - サーバーへの参加 / 退出
      ∟a:+session - サーバーへの参加
      ∟a:-session - サーバーの退出
      ∟a:chat - チャット
      ∟a:command - コマンド
      ∟a:kill - エンティティの殺害
      ∟a:sign - 看板への記入
      ∟a:username - ユーザーネームの変更
      ∟a:click - ドアやボタンなどの操作
    e:<ブロック / アイテム / エンティティ / ユーザー>
    i:<ブロック / アイテム / エンティティ>
    r:<範囲 or ワールド>
    t:<時間>
    u:<ユーザーネーム>
    ```
- <a href="https://github.com/Gamer-Iris/Linux/releases">GreetMate</a>操作（コマンド権限とロール3または4が必要）<br>
  - greetbanコマンド<br>
    ```
    /greetban プレイヤー名 BAN理由
    ```
  - greetroleコマンド<br>
    ```
    /greetrole set プレイヤー名 ロール番号
    /greetrole register プレイヤー名 ロール番号
    /greetrole del プレイヤー名
    ```
  - greetunbanコマンド<br>
    ```
    /greetunban プレイヤー名
    ```
- <a href="https://github.com/Test-Account666/PlugManX">PlugManX</a>操作（追加）<br>
  - プラグイン有効コマンド<br>
    ```
    /plugman enable プラグイン名
    ```
  - プラグイン無効コマンド<br>
    ```
    /plugman disable プラグイン名
    ```
  - プラグインリロードコマンド<br>
    ```
    /plugman reload プラグイン名
    ```
</details>
<details><summary><a href="https://minecraft-blog.net/?s=%E3%82%A8%E3%83%B3%E3%83%81%E3%83%A3%E3%83%B3%E3%83%88%E3%82%B3%E3%83%9E%E3%83%B3%E3%83%89">装備一式取得</a>操作</summary>

- ネザライトの剣<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|エンチャント⑤|エンチャント⑥|
  |:---:|:---:|:---:|:---:|:---:|:---:|
  |アンデッド特効（5）|ノックバック（1）|火属性（2）|ドロップ増加（3）|範囲ダメージ増加（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_sword[enchantments={smite:5,knockback:1,fire_aspect:2,looting:3,sweeping_edge:3,mending:1}]
  ```
- 弓<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|
  |:---:|:---:|:---:|:---:|
  |耐久力（3）|射撃ダメージ増加（5）|フレイム（1）|無限（1）|
  ```
  /minecraft:give @p bow[enchantments={unbreaking:3,power:5,flame:1,infinity:1}]
  ```
- メイス<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|
  |:---:|:---:|:---:|:---:|
  |耐久力（3）|修繕（1）|重撃（5）|ウィンドバースト（3）|
  ```
  /minecraft:give @p mace[enchantments={unbreaking:3,mending:1,density:5,wind_burst:3}]
  ```
- 盾<br>
  |エンチャント①|エンチャント②|
  |:---:|:---:|
  |耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p shield[enchantments={unbreaking:3,mending:1}]
  ```
- ネザライトのヘルメット<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|エンチャント⑤|
  |:---:|:---:|:---:|:---:|:---:|
  |ダメージ軽減（4）|水中呼吸（3）|水中採掘（1）|耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_helmet[enchantments={protection:4,respiration:3,aqua_affinity:1,unbreaking:3,mending:1}]
  ```
- ネザライトのチェストプレート<br>
  |エンチャント①|エンチャント②|エンチャント③|
  |:---:|:---:|:---:|
  |ダメージ軽減（4）|耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_chestplate[enchantments={protection:4,unbreaking:3,mending:1}]
  ```
- ネザライトのレギンス<br>
  |エンチャント①|エンチャント②|エンチャント③|
  |:---:|:---:|:---:|
  |ダメージ軽減（4）|耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_leggings[enchantments={protection:4,unbreaking:3,mending:1}]
  ```
- ネザライトのブーツ<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|エンチャント⑤|
  |:---:|:---:|:---:|:---:|:---:|
  |ダメージ軽減（4）|落下耐性（4）|水中歩行（3）|耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_boots[enchantments={protection:4,feather_falling:4,depth_strider:3,unbreaking:3,mending:1}]
  ```
- エリトラ<br>
  |エンチャント①|エンチャント②|
  |:---:|:---:|
  |耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p elytra[enchantments={unbreaking:3,mending:1}]
  ```
- ネザライトのツルハシ①<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|
  |:---:|:---:|:---:|:---:|
  |効率強化（5）|シルクタッチ（1）|耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_pickaxe[enchantments={efficiency:5,silk_touch:1,unbreaking:3,mending:1}]
  ```
- ネザライトのツルハシ②<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|
  |:---:|:---:|:---:|:---:|
  |効率強化（5）|耐久力（3）|幸運（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_pickaxe[enchantments={efficiency:5,unbreaking:3,fortune:3,mending:1}]
  ```
- ネザライトのシャベル<br>
  |エンチャント①|エンチャント②|エンチャント③|
  |:---:|:---:|:---:|
  |効率強化（5）|耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_shovel[enchantments={efficiency:5,unbreaking:3,mending:1}]
  ```
- ネザライトの斧<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|
  |:---:|:---:|:---:|:---:|
  |ダメージ増加（5）|効率強化（5）|耐久力（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_axe[enchantments={sharpness:5,efficiency:5,unbreaking:3,mending:1}]
  ```
- ネザライトのクワ<br>
  |エンチャント①|エンチャント②|エンチャント③|エンチャント④|
  |:---:|:---:|:---:|:---:|
  |効率強化（5）|耐久力（3）|幸運（3）|修繕（1）|
  ```
  /minecraft:give @p netherite_hoe[enchantments={efficiency:5,unbreaking:3,fortune:3,mending:1}]
  ```
</details>
<details><summary>環境設定操作</summary>

- <a href="https://luckperms.net/">LuckPerms</a>操作<br>
  - 権限追加
    ```
    /lp editor
    ゲーム内で生成されたURLを開く
    以下を設定
    +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    （グループ_サーバー所有者）
    greetmate.command.greetban
    greetmate.command.greetunban
    greetmate.command.greetrole
    （PlugManX追加時）
    plugman.enable
    plugman.disable
    plugman.reload
    （グループ_default）
    bungeecord.command.server
    multiverse.portal.access.*（Multiverse-Portals追加時）
    +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    ```
- 標準構成の作成・復元<br>
  [初期設定](https://github.com/Gamer-Iris/Linux/blob/main/docs/minecraft.md)の`./setup.sh apps`で両サーバーのworldに次の資源を用意します。<br>
  `resource`、`resource_nether`、`resource_the_end`

  [運用手順](https://github.com/Gamer-Iris/Linux/blob/main/docs/operations.md#proc-7)に従い、ubuntu-101の管理ユーザーで`~/Linux/platforms/setup`から操作します。

  - 初回の運用設定で資源の基準を保存します。<br>
    基準がなければ作成規則を確かめ、`./setup.sh resource-baseline`で保存します。
  - `./setup.sh refresh-resource`で両サーバーの資源3種類だけを基準に戻します。<br>
    承認する場合だけ`RESET RESOURCE WORLDS`と入力します。<br>
    中断したら同じ操作で再開し、内容を照合できなければ停止を保って旧版の場所を確認します。
  - アプリ全体を復元する場合は`./setup.sh restore-apps --run 識別子`を使います。
- <a href="https://mvplugins.org/core/fundamentals/commands-usage/">Multiverse</a>操作（追加）<br>
  以下は資源を独立したワールドとして管理する別構成の例です。<br>
  - 一覧・spawn作成・移動（移動先は一覧で確認）
    ```
    /mv list
    /mv create spawn normal --world-type flat
    /mv list
    /mv tp resource
    /mv tp resource_nether
    /mv tp resource_the_end
    /mv tp spawn
    /mv tp world
    /mv tp world_nether
    /mv tp world_the_end
    【Multiverse-NetherPortals追加時】
    /mvnp link nether resource resource_nether
    /mvnp link nether resource_nether resource
    /mvnp link end resource resource_the_end
    /mvnp link end resource_the_end resource
    【Multiverse-Inventories追加時、退避後に共有対象を追加】
    /mvinv add-worlds default resource,resource_nether,resource_the_end
    ```
  - ワールド編集
    ```
    【spawnワールドで作業】
    /mv modify set difficulty peaceful
    /mv entity-spawn-config modify spawn animal set spawn false
    /mv entity-spawn-config modify spawn monster set spawn false
    /mv modify set hunger false
    /mv modify set gamemode adventure
    /mv modify set bed-respawn false
    /mv modify set allow-flight false
    /mv setspawn
    /setworldspawn

    【resourceワールドで作業】
    /mv modify set bed-respawn true
    /mv modify set pvp false
    /mv modify set respawn-world resource
    /mv setspawn

    【resource_netherワールドで作業】
    /mv modify set bed-respawn false
    /mv modify set pvp false
    /mv modify set respawn-world resource

    【resource_the_endワールドで作業】
    /mv modify set bed-respawn false
    /mv modify set pvp false
    /mv modify set respawn-world resource

    【worldワールドで作業】
    /mv modify set bed-respawn true
    /mv modify set respawn-world world
    /mv setspawn

    【world_netherワールドで作業】
    /mv modify set bed-respawn false
    /mv modify set respawn-world world

    【world_the_endワールドで作業】
    /mv modify set bed-respawn false
    /mv modify set respawn-world world
    ```
  - ポータル設定（Multiverse-Portals追加時）
    ```
    【spawnワールドで作業】
    /mvp wand
    ポータルの範囲を決める
    /mvp create spawn-original
    別のポータルの範囲を決める
    /mvp create spawn-resource

    【worldワールドで作業】
    /mvp wand
    ポータルの範囲を決める
    /mvp create original-spawn
    /mvp select spawn-original
    /mvp modify destination p:original-spawn
    /mvp select original-spawn
    /mvp modify destination p:spawn-original

    【resourceワールドで作業】
    /mvp wand
    ポータルの範囲を決める
    /mvp create resource-spawn
    /mvp select spawn-resource
    /mvp modify destination p:resource-spawn
    /mvp select resource-spawn
    /mvp modify destination p:spawn-resource
    ```
- <a href="https://worldguard.enginehub.org/en/latest/regions/commands/">WorldGuard</a>操作（追加）<br>
  - 地域保護（範囲選択はWorldEditを使用）
    ```
    【対象ワールドで作業】
    //wand
    保護したい範囲を決める
    /rg define リージョン名
    /rg addmember リージョン名 ユーザー名
    /rg flags リージョン名
    ```
- <a href="https://www.spigotmc.org/resources/chunky.81534/">Chunky</a>操作<br>
  - チャンク生成（境界を変更する例。現在地を中心に一辺5000ブロック）
    ```
    【対象ワールドで作業】
    /worldborder center ~ ~
    /worldborder set 5000 0
    /chunky worldborder チャンクを生成したいワールド
    /chunky start
    /chunky progress
    ```
- <a href="https://wiki.placeholderapi.com/users/commands/">PlaceholderAPI</a>操作（追加）<br>
  - 変数設定
    ```
    /papi ecloud download Player
    /papi ecloud download Server
    /papi ecloud download Bungee
    /papi reload
    ```
</details>
<details><summary>サーバーの構築・運用</summary>

構築と運用は[Linuxの手順書](https://github.com/Gamer-Iris/Linux)に従います。

</details>
<details><summary>コミットコメントのルール</summary>

`種類(対象): 変更内容` の形で書く。

| 種類 | 使う場面 | 例 |
|---|---|---|
| `feat` | 機能・設定・コンテンツの追加 | `feat(command): 装備一式にトライデントを追加` |
| `fix` | 不具合・誤りの修正 | `fix(command): ポータル設定のコマンドの誤りを修正` |
| `chore` | 版の更新、日常の保守 | `chore(image): ワールド選択画面の画像を更新` |
| `docs` | README・手順書の変更 | `docs(readme): Chunkyの操作手順を追記` |
| `refactor` | 動作を変えない整理 | `refactor(readme): コマンドの並び順を整理` |
| `revert` | 変更の取り消し | `revert: 装備一式の変更を取り消し` |

- 個別に戻せるよう、1コミット1変更とし、1行目は日本語で50文字以内を目安に書く。
- 対象は`command`（コマンド集）、`image`（画像）、`readme`などで、全体の変更では省く。
- 理由や戻し方が必要なときは、1行空けて本文に書く。
- 誰でも読めるため、パスワード・token・メールアドレス・プレイヤー名は書かない。
- 最初の登録は `feat: 新規作成` とする。

本文を付ける例:

```
fix(command): 弓の取得コマンドの誤りを修正

Minecraftの版の更新で、エンチャントの指定方法が変わったため。
```
</details>

## 機械の点検
変更時にリンクの書式、画像の参照、秘密の混入とコマンド例を確認します。
