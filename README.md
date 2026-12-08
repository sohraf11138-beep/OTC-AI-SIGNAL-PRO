# OTC-AI-SIGNAL-PRO
Quotex OTC AI Signal Dashboard
<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>OTC AI SIGNAL PRO</title>

<style>
*{box-sizing:border-box}
body{
 margin:0;
 background:#090e19;
 color:white;
 font-family:Arial,sans-serif;
}
header{
 background:#111a2b;
 padding:20px 15px;
 border-bottom:1px solid #26344c;
}
header h1{
 color:#00d99a;
 font-size:23px;
 margin:0;
}
header p{color:#9eacc2;font-size:12px}
.container{padding:15px;max-width:1000px;margin:auto}
.stats{
 display:grid;
 grid-template-columns:repeat(2,1fr);
 gap:10px;
}
.card{
 background:#151f31;
 border:1px solid #28364c;
 border-radius:12px;
 padding:15px;
 margin-bottom:12px;
}
.card small{color:#9aa9bd}
.card h2{margin:9px 0;color:#00d99a}
h3{font-size:16px}
select,input{
 width:100%;
 padding:13px;
 border-radius:8px;
 border:1px solid #34445d;
 background:#0c1423;
 color:white;
 margin:7px 0;
}
button{
 border:0;
 padding:12px;
 border-radius:8px;
 background:#00b981;
 color:white;
 font-weight:bold;
 cursor:pointer;
}
button:disabled{opacity:.5}
.full{width:100%}
table{
 width:100%;
 border-collapse:collapse;
 font-size:12px;
}
td,th{
 padding:12px 5px;
 border-bottom:1px solid #29364a;
 text-align:left;
}
th{color:#9eacc2}
.badge{
 color:#ffc857;
 font-weight:bold;
}
.muted{color:#9eacc2;font-size:12px}
#pairs{max-height:350px;overflow:auto}
footer{
 text-align:center;
 color:#77869c;
 padding:25px;
 font-size:12px;
}
@media(min-width:650px){
 .stats{grid-template-columns:repeat(4,1fr)}
}
</style>
</head>

<body>

<header>
<h1>🚀 OTC AI SIGNAL PRO</h1>
<p>QUOTEX EXCLUSIVE • 1 MINUTE ANALYSIS</p>
</header>

<div class="container">

<div class="stats">
<div class="card">
<small>TOTAL PAIRS</small>
<h2 id="total">43</h2>
</div>
<div class="card">
<small>ACTIVE SIGNALS</small>
<h2 id="active">0</h2>
</div>
<div class="card">
<small>WIN</small>
<h2 id="wins">0</h2>
</div>
<div class="card">
<small>LOSS</small>
<h2 id="losses">0</h2>
</div>
</div>

<div class="card">
<h3>📡 MARKET SCANNER</h3>
<p class="muted">
ডেটা সংযোগের অপেক্ষায়। কোনো ভুয়া লাইভ সিগন্যাল দেখানো হচ্ছে না।
</p>
<button class="full" disabled>WAITING FOR API CONNECTION</button>
</div>

<div class="card">
<h3>⭐ BEST SIGNALS</h3>
<p class="muted">লাইভ ডেটা না পাওয়া পর্যন্ত কোনো ট্রেড সুপারিশ করা হবে না।</p>
<table>
<thead>
<tr>
<th>PAIR</th>
<th>SIGNAL
