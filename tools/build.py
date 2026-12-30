# 商品・期間の内容から index.html を作る： python tools/build.py
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
SHOP='https://item.rakuten.co.jp/sawaicoffee-wellness/'
FUKU=SHOP+'fukubukuro2027/'
WD='https://event.rakuten.co.jp/newyear/campaign/wonderful/'
PU='https://event.rakuten.co.jp/newyear/campaign/pointup/'
TOP='https://www.rakuten.co.jp/sawaicoffee-wellness/'
EX='target="_blank" rel="noopener"'
fav=lambda iid,n:f'<a class="fav" href="https://my.bookmark.rakuten.co.jp/?func=reg&amp;svid=101&amp;shop_bid=440726&amp;iid={iid}&amp;itype=1" {EX} aria-label="{n}をお気に入りに登録"></a>'

# 福袋の中身（画像, 名前, 内容量, ひとこと）
INSIDE=[
 ('trigone','トリゴネコーヒー<small>（カフェイン入り）</small>','8g×10袋','紅茶のようにすっきり。お湯を注ぐだけのティーバッグ。'),
 ('decaf','トリゴネコーヒー<small>（カフェインレス）</small>','8g×10袋','あっさりした口当たりはそのまま、カフェインレスで。'),
 ('yakuzen','薬膳コーヒー<br>アソート','8g×7袋','素材の香りを楽しむ、7つの味わい。'),
 ('herb','ハーブコーヒー<br>アソート','8g×4袋','ハーブがふわりと香る、カフェインレスの4種。'),
 ('tea','トリゴネコーヒー茶','10個入×1袋','コーヒーの「葉」でつくった、すっきりしたお茶。'),
 ('candy_a','トリゴネ飴','20個入×1袋','コーヒー味のひと粒でひと休み。'),
 ('candy_b','とろみ紅茶飴','20個入×1袋','紅茶の味わいを、飴でゆっくり。'),
 ('mat','珈琲のチカラ®で<br>消臭マット','1袋','気になる場所に、置くだけ。'),
]
# 全商品（画像, 商品ID, 楽天の商品番号, ラベル, 名前, 内容, 説明）
ITEMS=[
 ('p-trigone','454104','10000006','コーヒーバッグ','トリゴネコーヒー','7・30・100袋','紅茶のようにすっきりした味わい。通常とカフェインレスから選べます。'),
 ('p-yakuzen','yakuzen-coffee','10000023','ドリップバッグ','薬膳コーヒー','7・15・30袋','シナモンやしょうがなど、6種から選べるカフェインレス。'),
 ('p-herb','herb-coffee','10000024','ドリップバッグ','ハーブコーヒー','7・15・30袋','コーヒーにハーブの香りを添えて。夜にも楽しめるカフェインレス。'),
 ('p-tea15','torigonetea','10000003','ティーバッグ','トリゴネコーヒー茶','15袋入り','コーヒーの葉のお茶。やさしい香りで、水出しにも。'),
 ('p-tea10','torigonetea10','10000025','ティーバッグ','トリゴネコーヒー茶<br>お試し','10袋入り','はじめての方に。個包装なので、おすそ分けにも。'),
 ('p-gift','torigoneteagift','10000004','ギフト','トリゴネ<br>ギフトセット','計29袋入り','コーヒーとお茶の詰め合わせ。新年のごあいさつにも。'),
 ('p-deo','coffee-deodorizer','10000026','消臭','コーヒー消臭袋','3・10個入り','焙煎で出るコーヒーの副産物を活用。置くだけのニオイ対策。'),
 ('p-rabbit','deodorizer-rabbit','10000027','消臭','コーヒー消臭袋<br>うさぎ巾着','巾着ケース付き','玄関やお部屋に置きたくなる、うさぎの顔の巾着入り。'),
]
import re
plain=lambda s:re.sub(r'<small>|</small>','',s.replace('<br>',' '))
inside=''.join(f'''
      <li><span class="ph"><img src="img/{i}.webp" alt="" loading="lazy"></span><h3>{n}</h3><p class="q">{q}</p><p class="d">{d}</p></li>''' for i,n,q,d in INSIDE)
items=''.join(f'''
      <li><a class="ph" href="{SHOP}{u}/" {EX}><img src="img/{i}.jpg" width="640" height="640" alt="{plain(n)}" loading="lazy"></a>
        <p class="cat">{c}</p><h3>{n}</h3><p class="q">{q}</p><p class="d">{d}</p>
        <div class="row"><a class="btn red" href="{SHOP}{u}/" {EX}>価格を見る</a>{fav(iid,plain(n))}</div></li>''' for i,u,iid,c,n,q,d in ITEMS)
price='<p class="price"><span class="ship">送料<br>無料</span><b>3,392</b><span class="y"><small>税込</small>円</span></p>'

html=f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>新春初売り 2027｜ウエルネス福袋・店内全品ポイント5倍｜澤井珈琲ウエルネス</title>
<meta name="description" content="澤井珈琲ウエルネスの新春初売り。8種類が全部届くウエルネス福袋は税込3,392円・送料無料。1月1日0:00から3日23:59まで、店内全品ポイント5倍（エントリー不要）。">
<script>
/* 表示の切り替え（日本時間）
   wd＝1/1 23:59まで（最大7倍） fes＝1/3 23:59まで（店内全品5倍） after＝1/4から（福袋の案内だけ）
   確認用：URLの末尾に ?t=2027-01-02T12:00 を付けると、その日時の表示になる */
(function(){{var q=/[?&]t=([\\d\\-T:]+)/.exec(location.search),n=q?Date.parse(q[1]+':00+09:00'):Date.now(),
e=['2027-01-02T00:00','2027-01-04T00:00'].map(function(d){{return Date.parse(d+':00+09:00')}});
document.documentElement.className='js '+(n<e[0]?'p-wd':n<e[1]?'p-fes':'p-after');
if(!q)e.forEach(function(x){{var w=x-n;if(w>0&&w<864e5)setTimeout(function(){{location.reload()}},w+1500)}})}})();
</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@500;600&family=Noto+Sans+JP:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=5">
</head>
<body>
<header class="top"><a class="brand" href="{TOP}" {EX}>澤井珈琲ウエルネス</a><span>2027年 新春初売り</span></header>

<main id="top">
<section class="hero">
  <div class="art">
    <canvas class="fx" aria-hidden="true"></canvas>
    <i class="sun"></i>
    <svg class="hny" viewBox="0 0 600 600" role="img" aria-label="HAPPY NEW YEAR"><path id="arc" d="M72 300A228 228 0 0 1 528 300" fill="none"/><text><textPath href="#arc" startOffset="50%" text-anchor="middle">HAPPY NEW YEAR</textPath></text></svg>
    <img class="c1" src="img/fv-cloud1.webp" alt=""><img class="ume" src="img/ume-shiro.webp" alt=""><img class="fuji" src="img/fuji.webp" alt="">
    <img class="lady" src="img/hitsuji.webp" width="1522" height="937" alt="羊の家族がコーヒーを楽しむお正月のイラスト" fetchpriority="high">
    <p class="tate"><span>今年も、コーヒーのある</span><span>健やかな毎日を</span></p>
  </div>
  <div class="copy">
    <h1 class="wd"><span class="l1">元日の<b>23:59</b>まで</span><span class="l2"><span class="s"><small>ポイント</small>最大</span><b>7</b><i>倍</i></span></h1>
    <h1 class="fes"><span class="l1"><b>1</b>月<b>3</b>日<b>23:59</b>まで</span><span class="l2"><span class="s">店内<br>全品</span><b>5</b><span class="u"><small>ポイント</small><i>倍</i></span></span></h1>
    <h1 class="after"><span class="l1">8種類が全部届く</span><span class="l3">ウエルネス<br><em>福袋 <b>2027</b></em></span></h1>
    <p class="free wd">店内全品ポイント<b>5</b>倍はエントリー不要</p>
    <p class="free fes">エントリー不要</p>
    <p class="free after"><b>3,392</b>円（税込・送料無料）</p>
    <div class="btns"><a class="fvb gold" href="#fukubukuro">福袋を見る</a><a class="fvb wd fes" href="#point"><span class="wd">エントリーする</span><span class="fes">くわしく見る</span></a></div>
    <p class="note wd">※7倍はワンダフルデーにエントリーのうえ、合計3,000円（税込）以上のお買い物の場合。</p>
  </div>
</section>

<nav class="nav" aria-label="特集メニュー"><a class="ttl" href="{TOP}" {EX}>澤井珈琲ウエルネス</a>
  <div class="links"><a class="wd fes" href="#point">ポイント</a><a href="#fukubukuro">福袋</a><a href="#inside">福袋の中身</a><a href="#items">全商品</a></div></nav>

<a class="strip" href="#fukubukuro"><img src="img/all.webp" width="933" height="735" alt=""><span class="t"><span class="a">ウエルネス福袋 2027</span><span class="b"><span class="w">6,800円相当が入って</span> <b>3,392</b>円</span><span class="c">税込・送料無料</span></span><span class="go2">福袋を見る</span></a>

<section class="point wd fes" id="point">
  <div class="in">
    <div class="phead">
      <div class="wd"><h2>店内全品ポイント5倍は<br>エントリー不要</h2><p>元日はワンダフルデーにエントリーで、最大7倍。ポイントアップ祭の分は、お買い物の合計金額に応じて上乗せされます。</p></div>
      <div class="fes"><h2>店内全品ポイント5倍は<br>エントリー不要</h2><p>楽天市場の新春ポイントアップ祭にエントリーすると、お買い物の合計金額に応じて上乗せされます。</p></div>
      <img class="sheep" src="img/daruma.webp" width="280" height="280" alt="">
    </div>
    <div class="ways">
      <div class="way main"><p class="bar">エントリー不要</p>
        <p class="es">ウエルネスの3日間</p><h3>店内全品ポイント</h3>
        <p class="when"><b>1.1</b>（金）<b>0:00</b>〜<b>1.3</b>（日）<b>23:59</b></p>
        <p class="huge"><b>5</b>倍</p>
        <a class="go gold" href="#items">商品を見る</a></div>
      <div class="way wonder wd"><p class="bar">エントリーが必要</p>
        <p class="es">元日だけ</p><h3>ワンダフルデー</h3>
        <p class="when"><b>1.1</b>（金）<b>0:00</b>〜<b>23:59</b></p>
        <p class="huge"><b>3</b>倍</p>
        <p class="cond">合計3,000円（税込）以上のお買い物</p>
        <a class="go" href="{WD}" {EX}>3倍にエントリー</a></div>
      <div class="way fest"><p class="bar">エントリーが必要</p>
        <p class="es">楽天市場の3日間</p><h3>新春ポイントアップ祭</h3>
        <p class="when"><b>1.1</b>（金）<b>0:00</b>〜<b>1.3</b>（日）<b>23:59</b></p>
        <ol><li><span><b>2</b>倍</span><i>5,000円<br>以上</i></li><li><span><b>3</b>倍</span><i>10,000円<br>以上</i></li><li><span><b>5</b>倍</span><i>30,000円<br>以上</i></li><li><span><b>7</b>倍</span><i>45,000円<br>以上</i></li></ol>
        <a class="go" href="{PU}" {EX}>ポイントアップ祭にエントリー</a></div>
    </div>
    <ul class="notes">
      <li class="wd">※最大7倍：通常ポイント1倍に、店内全品5倍（+4倍）とワンダフルデー（+2倍）の特典を合わせた倍率です。新春ポイントアップ祭の特典は含みません。</li>
      <li class="wd">※ワンダフルデー：1月1日のお買い物合計3,000円（税込）以上が対象です。獲得上限は1,000ポイント（期間限定）です。</li>
      <li>※新春ポイントアップ祭：期間中の楽天市場でのお買い物合計金額（税込）に応じた倍率です。獲得上限は5,000ポイント（期間限定）です。</li>
      <li>※ワンダフルデーと新春ポイントアップ祭は、エントリー前のお買い物は対象になりません。倍率には通常ポイント1倍を含みます。くわしくは各エントリーページをご確認ください。</li>
    </ul>
  </div>
</section>

<section class="fuku" id="fukubukuro">
  <img class="ume2" src="img/ume-shiro.webp" alt="" loading="lazy">
  <div class="in">
    <div class="shead"><h2>ウエルネス福袋 2027</h2><p>コーヒーもお茶も、飴も、消臭マットも。<br>ウエルネスの味と香りを、まるごとひとまとめに。</p></div>
    <div class="card">
      <span class="ribbon">8種類が全部届く</span>
      <a class="ph" href="{FUKU}" {EX}><img src="img/fukubukuro.jpg" width="1000" height="1000" alt="ウエルネス福袋 2027" loading="lazy"></a>
      <div class="tx">
        <p class="worth">6,800円相当が入って</p>
        {price}
        <ul class="tags"><li>数量限定</li><li>1月4日より順次発送</li></ul>
        <p class="lead"><span class="wd">福袋ひとつで、ワンダフルデーの「合計3,000円以上」もクリア。元日のお買い物にぴったりです。</span><span class="fes">1月3日23:59までは、福袋もポイント5倍。エントリーなしでお買い物いただけます。</span><span class="after">毎日ちがう一杯を楽しめる、新年らしい福袋です。</span></p>
        <div class="row"><a class="btn red" href="{FUKU}" {EX}>福袋を購入する</a>{fav('10000031','ウエルネス福袋 2027')}</div>
      </div>
    </div>
  </div>
</section>

<section class="inside" id="inside">
  <div class="in">
    <div class="shead"><h2>福袋の中身</h2></div>
    <ul class="ins">{inside}
    </ul>
    <div class="again"><p class="worth">これ全部入って</p>{price}<a class="btn red" href="{FUKU}" {EX}>福袋を購入する</a>
      <p class="sm">数量限定のため、なくなり次第終了となります。</p></div>
  </div>
</section>

<section class="items" id="items">
  <img class="ume2" src="img/ume-shiro.webp" alt="" loading="lazy">
  <div class="in">
    <div class="shead"><h2>ウエルネスの全商品</h2><p><span class="wd fes">1月3日23:59まで、全品ポイント5倍。</span><span class="after">気になる一杯を、ふだんの暮らしに。</span></p></div>
    <ul class="grid">{items}
    </ul>
  </div>
</section>

<section class="closing">
  <h2>今年も、コーヒーのある<br>健やかな毎日を。</h2>
  <a class="btn gold" href="{FUKU}" {EX}>福袋を購入する</a>
  <div class="scene"><img class="fj" src="img/fuji.webp" alt="" loading="lazy"><img class="lady" src="img/hitsuji.webp" width="1522" height="937" alt="" loading="lazy"></div>
</section>
</main>
<footer><a class="brand" href="{TOP}" {EX}>澤井珈琲ウエルネス</a><a class="up" href="#top">ページの先頭へ</a></footer>
<div class="float"><span>ウエルネス福袋<b>3,392<small>円</small></b></span><a href="{FUKU}" {EX}>福袋を購入する</a></div>
<script>
/* 下の固定バー：FVを過ぎたら表示（スマホ） */
(function(){{var f=document.querySelector('.float'),h=document.querySelector('.hero');
if(!('IntersectionObserver' in window)){{f.classList.add('on');return}}
new IntersectionObserver(function(e){{f.classList.toggle('on',!e[0].isIntersecting)}}).observe(h)}})();
</script>
<script src="fx.js?v=6"></script>
</body>
</html>
'''
(ROOT/'index.html').write_text(html,encoding='utf-8',newline='\n')
print('index.html',len(html))
