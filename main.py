from agents import Agent, Runner

# 1. 역할별 에이전트 만들기
planner = Agent(
    name="기획 담당",
    instructions="""
너는 사업기획 담당자다.
사용자의 질문에 대해
1. 목적
2. 기대효과
3. 실행 방향
을 짧고 분명하게 정리하라.
""",
)

engineer = Agent(
    name="기술 담당",
    instructions="""
너는 기술 담당자다.
사용자의 질문에 대해
1. 기술적으로 가능한지
2. 필요한 구성요소
3. 구현 시 주의점
을 짧고 분명하게 정리하라.
""",
)

finance = Agent(
    name="재무 담당",
    instructions="""
너는 재무 담당자다.
사용자의 질문에 대해
1. 예상 비용 요소
2. 비용 부담 포인트
3. 비용을 줄이는 방법
을 짧고 분명하게 정리하라.
""",
)

judge = Agent(
    name="총괄 책임자",
    instructions="""
너는 최종 의사결정 책임자다.
입력된 여러 담당자의 의견을 종합하여
1. 최종 결론
2. 왜 그 결론인지
3. 지금 당장 할 일 3개
형태로 정리하라.
""",
)

# 2. 사용자 질문 입력
question = input("질문을 입력하세요: ")

# 3. 각 에이전트 실행
planner_result = Runner.run_sync(planner, question)
engineer_result = Runner.run_sync(engineer, question)
finance_result = Runner.run_sync(finance, question)

# 4. 각 결과를 합쳐서 총괄 에이전트에게 전달
combined_input = f"""
사용자 질문:
{question}

기획 담당 의견:
{planner_result.final_output}

기술 담당 의견:
{engineer_result.final_output}

재무 담당 의견:
{finance_result.final_output}
"""

judge_result = Runner.run_sync(judge, combined_input)

# 5. 화면 출력
print("\n" + "=" * 60)
print("기획 담당 의견")
print("=" * 60)
print(planner_result.final_output)

print("\n" + "=" * 60)
print("기술 담당 의견")
print("=" * 60)
print(engineer_result.final_output)

print("\n" + "=" * 60)
print("재무 담당 의견")
print("=" * 60)
print(finance_result.final_output)

print("\n" + "=" * 60)
print("최종 결론")
print("=" * 60)
print(judge_result.final_output)
