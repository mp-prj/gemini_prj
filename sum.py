# sum.py
try:
    # 사용자로부터 첫 번째 숫자 입력받기
    num1 = float(input("첫 번째 숫자를 입력하세요: "))
    
    # 사용자로부터 두 번째 숫자 입력받기
    num2 = float(input("두 번째 숫자를 입력하세요: "))
    
    # 두 숫자의 합 계산
    sum_result = num1 + num2
    
    # 결과 출력
    print(f"두 숫자의 합은: {sum_result} 입니다.")

except ValueError:
    print("유효한 숫자를 입력해주세요.")

