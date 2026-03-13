#프로그래머스 - 고득점 알고리즘 kit - 해시 - 전화번호 목록
def solution(phone_book):
    phone_set = set(phone_book)     #set은 해시테이블로 구현되어있음
    for number in phone_book:
        for i in range(1, len(number)):
            if number[:i] in phone_set:  # 현재 number의 부분에 phone_book에 존재 한다면 False 
                return False
    return True

print(solution(["119", "97674223", "1195524421"]))
print(solution(["123", "456", "789"]))
print(solution(["12", "123", "1235", "567", "88"]))