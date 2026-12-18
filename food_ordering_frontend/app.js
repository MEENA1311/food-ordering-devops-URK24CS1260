const API='https://food-api-gateway-kcbd.onrender.com/api';
const $=s=>document.querySelector(s);
const fallbackRestaurants=[
 {id:1,name:'Campus Cafe',location:'Karunya Campus',image:'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=700&q=80',rating:'4.8'},
 {id:2,name:'Spice Garden',location:'Coimbatore',image:'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=700&q=80',rating:'4.7'},
 {id:3,name:'Green Bowl',location:'Coimbatore',image:'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=700&q=80',rating:'4.9'}
];
const foods=[
 {id:'f1',name:'Classic Smash Burger',category:'Mains',price:229,description:'Juicy grilled patty, cheddar & house sauce.',image:'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=700&q=80'},
 {id:'f2',name:'Margherita Pizza',category:'Mains',price:279,description:'Fresh basil, mozzarella & tomato.',image:'https://images.unsplash.com/photo-1579751626657-72bc17010498?w=700&q=80'},
 {id:'f3',name:'Crispy Loaded Fries',category:'Sides',price:149,description:'Golden fries with a delicious topping.',image:'https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=700&q=80'},
 {id:'f4',name:'Fresh Garden Bowl',category:'Mains',price:199,description:'A bright, crunchy bowl of goodness.',image:'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=700&q=80'},
 {id:'f5',name:'Chocolate Brownie',category:'Sides',price:119,description:'Rich, fudgy and made for sharing.',image:'https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=700&q=80'},
 {id:'f6',name:'Iced Coffee',category:'Drinks',price:99,description:'Smooth coffee poured over ice.',image:'https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=700&q=80'}
];
let restaurants=fallbackRestaurants,cart=JSON.parse(localStorage.getItem('craveCart')||'[]'),currentUser=JSON.parse(localStorage.getItem('craveUser')||'null'),filter='All';
const money=n=>'₹'+Number(n).toFixed(0);
async function api(path,options={}){const res=await fetch(API+path,{...options,headers:{'Content-Type':'application/json',...(options.headers||{})}});const data=await res.json().catch(()=>({}));if(!res.ok)throw new Error(data.error||'Request failed ('+res.status+')');return data}
function toast(msg){const el=$('#toast');el.textContent=msg;el.classList.add('show');setTimeout(()=>el.classList.remove('show'),2500)}
function renderRestaurants(){const grid=$('#restaurantGrid');grid.innerHTML=restaurants.map(r=>`<article class="restaurant-card"><img src="${r.image||fallbackRestaurants[(Number(r.id)||1)%3].image}" alt="${r.name}" loading="lazy"><div class="restaurant-info"><h3>${r.name}</h3><p>${r.location||'Your neighbourhood favourite'}</p><div class="restaurant-meta"><span>★ ${r.rating||'4.8'} · Popular</span><span>Explore ↗</span></div></div></article>`).join('')}
function renderFoods(){const visible=foods.filter(f=>filter==='All'||f.category===filter);$('#foodGrid').innerHTML=visible.map(f=>`<article class="food-card"><img src="${f.image}" alt="${f.name}" loading="lazy"><div class="food-info"><div><h3>${f.name}</h3><p>${f.description}</p></div><span class="food-price">${money(f.price)}</span></div><button class="add-btn" data-add="${f.id}">＋ Add to bag</button></article>`).join('')}
function saveCart(){localStorage.setItem('craveCart',JSON.stringify(cart));renderCart()}
function renderCart(){const count=cart.reduce((s,x)=>s+x.qty,0),total=cart.reduce((s,x)=>s+x.price*x.qty,0);$('#cartCount').textContent=count;$('#drawerCount').textContent='('+count+')';$('#cartTotal').textContent=money(total);$('#cartItems').innerHTML=cart.length?cart.map(x=>`<div class="cart-row"><div><b>${x.name}</b><small>${money(x.price)} each</small></div><div class="qty"><button data-qty="${x.id}" data-delta="-1">−</button><b>${x.qty}</b><button data-qty="${x.id}" data-delta="1">＋</button></div></div>`).join(''):'<p class="muted">Your bag is waiting for something delicious.</p>'}
function addFood(id){const f=foods.find(x=>x.id===id),found=cart.find(x=>x.id===id);if(found)found.qty++;else cart.push({...f,qty:1});saveCart();toast(f.name+' added to your bag')}
function openCart(){$('#overlay').classList.add('show');$('#cartDrawer').classList.add('open')}function closeCart(){$('#overlay').classList.remove('show');$('#cartDrawer').classList.remove('open')}
async function loadRestaurants(){try{const data=await api('/restaurants');if(Array.isArray(data)&&data.length)restaurants=data}catch(e){console.warn('Restaurant service:',e.message)}renderRestaurants()}
$('#filters').addEventListener('click',e=>{const b=e.target.closest('[data-filter]');if(!b)return;filter=b.dataset.filter;document.querySelectorAll('.filter').forEach(x=>x.classList.toggle('active',x===b));renderFoods()});
$('#foodGrid').addEventListener('click',e=>{const b=e.target.closest('[data-add]');if(b)addFood(b.dataset.add)});
$('#cartItems').addEventListener('click',e=>{const b=e.target.closest('[data-qty]');if(!b)return;const item=cart.find(x=>x.id===b.dataset.qty);if(item){item.qty+=Number(b.dataset.delta);if(item.qty<=0)cart=cart.filter(x=>x.id!==item.id);saveCart()}});
$('#cartOpen').onclick=openCart;$('#cartClose').onclick=closeCart;$('#overlay').onclick=closeCart;
$('#loginOpen').onclick=()=>$('#loginDialog').showModal();
$('#loginForm').addEventListener('submit',async e=>{e.preventDefault();const name=$('#userName').value.trim(),email=$('#userEmail').value.trim();try{const u=await api('/users',{method:'POST',body:JSON.stringify({name,email})});currentUser={id:u.id,name,email};localStorage.setItem('craveUser',JSON.stringify(currentUser));$('#loginDialog').close();$('#loginOpen').textContent=name.split(' ')[0];toast('Welcome, '+name+'!')}catch(err){$('#loginMessage').textContent=err.message+' — if you already registered, continue browsing and contact the project admin to check the user service.'}});
$('#checkoutBtn').onclick=async()=>{if(!cart.length){toast('Your bag is empty');return}if(!currentUser){closeCart();$('#loginDialog').showModal();toast('Please enter your details first');return}const total=cart.reduce((s,x)=>s+x.price*x.qty,0),items=cart.map(x=>({menu_item_id:x.id,name:x.name,quantity:x.qty,price:x.price}));try{const order=await api('/orders',{method:'POST',body:JSON.stringify({user_id:currentUser.id,items,total})});cart=[];saveCart();closeCart();toast('Order placed! Order #'+order.id)}catch(err){toast('Could not place order: '+err.message)}};
if(currentUser)$('#loginOpen').textContent=currentUser.name.split(' ')[0];renderFoods();renderCart();loadRestaurants();