player_records = [
    ("Levi", 120, 2500),      
    ("SofM", 150),           
    ("Optimus", 100, "N/A"),  
    ("Kiaya", 110, 2600)      # Tuyển thủ phía sau vẫn nhận thưởng bình thường
]

def calculate_bonus(matches_played: int, mmr_rating) -> float:

    return (matches_played * 10) + (int(mmr_rating) * 0.5)


def process_end_of_season_bonuses(records):
 
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for player_record in records:
        player_name = player_record[0] if len(player_record) > 0 else "Unknown"
        
        try:
            matches_played = player_record[1]
            mmr_rating = player_record[2]
            
            bonus_rp = calculate_bonus(matches_played, mmr_rating)
            
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp:.1f} RP")
            
        except IndexError:
            print(f"{player_name}:  Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"{player_name}:  Dữ liệu MMR không hợp lệ!")
            continue

# Khởi chạy hệ thống trao thưởng
if __name__ == "__main__":
    process_end_of_season_bonuses(player_records)