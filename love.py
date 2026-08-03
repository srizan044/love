<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Special Question ❤️</title>

<style>
body{
    margin:0;
    font-family:Arial, sans-serif;
    background:linear-gradient(135deg,#ff758c,#ff7eb3);
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}

.box{
    background:white;
    width:350px;
    padding:25px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 0 20px rgba(0,0,0,.2);
}

h1{
    color:#ff0066;
}

select{
    width:100%;
    padding:10px;
    font-size:18px;
    border-radius:10px;
    margin-top:15px;
}

button{
    margin-top:20px;
    padding:12px 25px;
    font-size:18px;
    border:none;
    border-radius:10px;
    background:#ff0066;
    color:white;
    cursor:pointer;
}

button:hover{
    background:#d60057;
}

#result{
    margin-top:25px;
    font-size:28px;
    color:#ff0066;
    font-weight:bold;
}
</style>

</head>
<body>

<div class="box">

<h1>❤️ WELCOME ❤️</h1>

<h3>Choose One Option</h3>

<select id="choice">
<option value="">-- Select --</option>
<option value="1">Option 1</option>
<option value="2">Option 2</option>
<option value="3">Option 3</option>
<option value="4">Option 4</option>
</select>

<br>

<button onclick="showResult()">Submit</button>

<div id="result"></div>

</div>

<script>

function showResult(){

let c=document.getElementById("choice").value;
let ans="";

if(c=="1"){
ans="🤪 HABLAMUKHO";
}
else if(c=="2"){
ans="💍 HUSBAND";
}
else if(c=="3"){
ans="🥰 BEST FRIEND";
}
else if(c=="4"){
ans="❤️ BEST FRIEND + HUSBAND ❤️";
}
else{
ans="Please select an option!";
}

document.getElementById("result").innerHTML=ans;

}

</script>

</body>
</html>