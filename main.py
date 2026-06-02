import os
import argparse
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_content(topic: str, content_type: str) -> str:
    if content_type == "video":
        system_prompt = (
            "당신은 전문적인 영상 스크립트 작가입니다. "
            "주어진 주제에 대해 시청자의 시선을 끄는 오프닝, 핵심 내용이 담긴 본론, "
            "행동을 유도(Call to Action)하는 결론으로 구성된 대본을 작성하세요. "
            "화면 전환이나 자막에 대한 지시문도 괄호 [ ] 안에 포함해주세요."
        )
    elif content_type == "blog":
        system_prompt = (
            "당신은 SEO(검색엔진 최적화) 전문가이자 블로거입니다. "
            "주어진 주제에 대해 검색 노출이 잘 되도록 적절한 소제목(H2, H3)을 사용하고, "
            "가독성이 뛰어난 마크다운(Markdown) 형식의 블로그 포스팅을 작성하세요. "
            "글의 서두에는 흥미를 유발하는 도입부를 넣으세요."
        )
    else:
        raise ValueError("지원하지 않는 콘텐츠 유형입니다.")

    print(f"[{content_type.upper()}] 콘텐츠 생성 중... (주제: {topic})")
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"주제: {topic}"}
        ],
        temperature=0.7,
        max_tokens=2000
    )
    
    return response.choices[0].message.content

def save_to_file(content: str, topic: str, content_type: str):
    if not os.path.exists("outputs"):
        os.makedirs("outputs")
        
    date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = "".join(x for x in topic if x.isalnum() or x in " -_").replace(" ", "_")
    file_path = f"outputs/{date_str}_{content_type}_{safe_topic}.md"
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"✅ 파일 저장 완료: {file_path}")

def main():
    parser = argparse.ArgumentParser(description="AI 다중 채널 콘텐츠 자동 생성기")
    parser.add_argument("topic", type=str, help="콘텐츠를 생성할 주제어 또는 키워드")
    parser.add_argument("--type", choices=['video', 'blog', 'all'], default='all', 
                        help="생성할 콘텐츠 유형 (기본값: all)")
    
    args = parser.parse_args()
    
    if args.type in ['video', 'all']:
        video_script = generate_content(args.topic, "video")
        save_to_file(video_script, args.topic, "video")
        
    if args.type in ['blog', 'all']:
        blog_post = generate_content(args.topic, "blog")
        save_to_file(blog_post, args.topic, "blog")

if __name__ == "__main__":
    main()