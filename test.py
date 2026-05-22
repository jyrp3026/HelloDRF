def solution(my_string, letter):
    answer = ''
    for i in my_string:
        if i != letter:
            answer += i
    return answer


a = "BCBdbe"
b = "B"
print(solution(a, b))