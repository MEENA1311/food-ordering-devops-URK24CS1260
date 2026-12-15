<?php
session_start();
$pdo = new PDO("mysql:host=localhost;dbname=food_ordering;charset=utf8mb4", "root", "", [
 PDO::ATTR_ERRMODE=>PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE=>PDO::FETCH_ASSOC
]);
function h($v){return htmlspecialchars((string)$v, ENT_QUOTES, 'UTF-8');}
function need_login(){if(empty($_SESSION['user'])){header('Location: login.php');exit;}}
function msg($s){$_SESSION['msg']=$s;}
