import os
import time
import random
from instagrapi import Client

cl = Client()

USERNAME = os.environ["INSTAGRAM_USERNAME"]
PASSWORD = os.environ["INSTAGRAM_PASSWORD"]
TARGET_PAGE = os.environ["INSTAGRAM_TARGET_PAGE"]

cl.set_country("US")
cl.set_locale("en_US")

print("ბოტი იწყებს მუშაობას...")

try:
    print("მიმდინარეობს სისტემაში შესვლა...")
    cl.login(USERNAME, PASSWORD)
    print("შესვლა წარმატებულია!")
except Exception as login_error:
    print(f"ვერ მოხერხდა შესვლა. შეცდომა: {login_error}")
    exit()

# === განახლებული ნაწილი ხალხის მოსაძებნად ===
try:
    print(f"ვუკავშირდები გვერდს: {TARGET_PAGE}...")
    target_user_id = cl.user_id_from_username(TARGET_PAGE)
    time.sleep(3)
    
    # ვიღებთ ამ გვერდის ბოლო პოსტს
    print("ვეძებ ბოლო პოსტებს...")
    medias = cl.user_medias(target_user_id, amount=1)
    
    if medias:
        latest_media_id = medias[0].id
        print("ამომაქვს ბოლო პოსტის დამლაიქებლების სია...")
        
        # ვიღებთ ამ პოსტის დამლაიქებელ აქტიურ ხალხს
        users = cl.media_likers(latest_media_id)
        print(f"ნაპოვნია {len(users)} აქტიური მომხმარებელი. ვიწყებ გამოწერას...")
        
        # ავტომატური გამოწერა
        for user in users[:10]: # შემოვიფარგლოთ პირველი 10 კაცით ტესტისთვის
            try:
                cl.user_follow(user.pk)
                print(f"წარმატებით გამოვიწერე: {user.username}")
                
                sleep_time = random.randint(70, 130)
                print(f"ველოდები {sleep_time} წამს...")
                time.sleep(sleep_time)
            except Exception as follow_error:
                print(f"ვერ გამოვიწერე {user.username}: {follow_error}")
                time.sleep(10)
    else:
        print("ამ გვერდზე პოსტები ვერ მოიძებნა.")
            
except Exception as main_error:
    print(f"მთავარი შეცდომა: {main_error}")
