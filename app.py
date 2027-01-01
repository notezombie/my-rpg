import os
import random
import streamlit as st

s = st.session_state

def new_game():
    s.hp, s.lv, s.exp, s.enemy, s.potion = 60, 1, 0, 30, 3
    s.log = "มอนสเตอร์ปรากฏตัว!"

def enemy_turn():
    dmg = random.randint(3, 8)
    s.hp = max(0, s.hp - dmg)
    s.log += f" | โดนโจมตี {dmg}"

def attack():
    hit = random.randint(5, 10) + s.lv * 2
    s.enemy -= hit
    s.log = f"คุณโจมตี {hit}"
    if s.enemy > 0:
        enemy_turn()
        return
    s.exp += 10
    s.enemy = 30 + s.lv * 5
    s.log += " | ชนะ! ตัวใหม่มาแล้ว"
    if s.exp >= s.lv * 20:
        s.lv += 1
        s.exp = 0
        s.hp = 50 + s.lv * 10
        s.potion += 1
        s.log += " | เลเวลอัป!"

def heal():
    s.potion -= 1
    s.hp = min(50 + s.lv * 10, s.hp + 25)
    s.log = "คุณดื่มยา"
    enemy_turn()

def picture(box, file, emoji):
    if os.path.exists(file):
        box.image(file, width=150)
    else:
        box.header(emoji)

if "hp" not in s:
    new_game()

st.title("RPG จิ๋ว")
left, right = st.columns(2)
picture(left, "hero.png", "🧙")
picture(right, "monster.png", "🐉")

left.write(f"❤️ {s.hp}  ⭐ Lv.{s.lv}  EXP {s.exp}")
right.write(f"❤️ {max(0, s.enemy)}")
st.info(s.log)

dead = s.hp <= 0
st.button("⚔️ โจมตี", on_click=attack, disabled=dead)
st.button(f"🧪 ดื่มยา ({s.potion})", on_click=heal,
          disabled=dead or s.potion == 0)
if dead:
    st.error("เกมจบ")
st.button("🔄 เริ่มใหม่", on_click=new_game)
