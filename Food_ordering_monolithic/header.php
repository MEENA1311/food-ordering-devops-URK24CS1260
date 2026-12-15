<?php require_once 'config.php'; ?>
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title><?= h($title ?? 'TastyGo') ?></title><link rel="stylesheet" href="assets/style.css"></head><body>
<header><a class="logo" href="index.php">🍽 TastyGo</a><nav><a href="restaurants.php">Restaurants</a><a href="cart.php">Cart (<?= array_sum($_SESSION['cart']??[]) ?>)</a>
<?php if(!empty($_SESSION['user'])): ?><a href="my_orders.php">My Orders</a><?php if($_SESSION['user']['role']==='admin'): ?><a href="admin.php">Admin</a><?php endif; ?><span>Hi, <?= h($_SESSION['user']['name']) ?></span><a href="logout.php">Logout</a><?php else: ?><a href="login.php">Login</a><a href="register.php">Sign up</a><?php endif; ?></nav></header><main class="wrap">
<?php if(!empty($_SESSION['msg'])): ?><div class="notice"><?= h($_SESSION['msg']); unset($_SESSION['msg']); ?></div><?php endif; ?>
