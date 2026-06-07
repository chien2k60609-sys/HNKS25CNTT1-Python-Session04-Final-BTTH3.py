import itertools

teams_list = []
match_schedule = []

def input_teams():
    global teams_list
    print("--- NHẬP DANH SÁCH ---")
    teams = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    temp_list = [team.strip().upper() for team in teams.split(",") if team.strip() != ""]
    teams_list = list(dict.fromkeys(temp_list))
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def create_schedule():
    global match_schedule
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
    matches = itertools.combinations(teams_list, 2)
    match_schedule = [f"{team1} vs {team2}" for team1, team2 in matches]
    for i in range(len(match_schedule)):
        print(f"{i+1}. {match_schedule[i]}")
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

def generate_match_ids():
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    if len(match_schedule) == 0:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
    for i in range(len(match_schedule)):
        team1, team2 = match_schedule[i].split(" vs ")
        code1 = f"{team1[:3]:X<3}"
        code2 = f"{team2[:3]:X<3}"
        match_id = f"M{i+1:02d}-{code1}-{code2}"
        print(f"Trận {i+1} ({match_schedule[i]}) -> ID: {match_id}")

def main():
    while True:
        print("""
============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================
""")
        choice = int(input("Chọn chức năng (1-4): "))
        match choice:
            case 1:
                input_teams()
            case 2:
                create_schedule()
            case 3:
                generate_match_ids()
            case 4:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
main()