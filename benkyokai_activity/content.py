# 活動ページに出す WG の情報。WG が自分で書き換える（変えたら PR を出す）。
#
# 個人の名前・連絡先は書かない（メンバーは Classroom と Chat で分かる）。

# WG 一覧のカードと同じ識別子と名前
CODE = 'WG-04'
NAME = '学習会'

# 何をしている WG かを 1 文で。ページの見出しの下に出る
LEAD = 'テーマごとのサブグループに分かれて学び、学んだことを WG のみんなで共有する WG です。'

# WG の紹介。空行で段落を分ける
INTRO = '''
同じテーマに関心のあるメンバーがサブグループをつくって学び、その成果を WG 全体で共有します。
テーマは次の 6 つです。メンバーの集まったテーマから動かしています。

（資格）IPA基本情報技術者（成果物あり）、Python、WebDBアプリケーションの仕組み、
CMMI、BABOK、（資格）統計検定２級

チケットの「プロジェクト」がテーマにあたります。テーマごとの進み具合も、このページで見られます。
'''

# 構想資料（templates/benkyokai_activity/slides.html）。まだ無いうちは None のままにする。
# 入れると、トップに案内が出て /slides/ が開く
SLIDES_TITLE = None
SLIDES_SUMMARY = ''

# トップの「関連リンク」。（名前, URL）を並べる。WG が作っている Web アプリなど
LINKS = [
    # テーマ「（資格）IPA基本情報技術者」で使っている対策アプリ。ソースは homepage の works/fe にあり、運営が持つ
    ('（資格）IPA基本情報技術者：IPA基本情報技術者試験問題集', 'https://funitclub.org/fe/'),
]

# チケットを読む GitHub のリポジトリ（funITclub/ の下）。チケットは会員がここに直接書く。
# 題名と本文は活動ページで一般公開される（issue テンプレートにも書いてある）
GITHUB_REPO = 'wg-benkyokai'

# ステータス・優先度・期日などを持つ org の Project の番号（https://github.com/orgs/funITclub/projects/<番号>）。
# org のテンプレートから複製して入れる（wg-activity スキルの手順）。None のあいだは Issue の
# Open/Closed とラベルだけで動き、優先度・期日・プロジェクトは出ない
GITHUB_PROJECT = 6

# 「参加するには」のリンク先。WG 一覧の「WG に参加」から入ってもらう
JOIN_URL = 'https://funitclub.org/wg/'


def as_dict():
    """テンプレートに渡す形。"""
    return {
        'code': CODE,
        'name': NAME,
        'lead': LEAD,
        'intro': INTRO.strip(),
        'slides_title': SLIDES_TITLE,
        'slides_summary': SLIDES_SUMMARY,
        'links': LINKS,
        'join_url': JOIN_URL,
    }
