"""
위키 문법 렌더링 유틸리티
"""
import markdown
from markdown.extensions import tables, fenced_code, codehilite, toc


def render_wiki_content(raw_text: str) -> str:
    """
    위키 문법(마크다운)을 HTML로 렌더링
    
    Args:
        raw_text: 원본 위키 문법 텍스트
        
    Returns:
        렌더링된 HTML 문자열
    """
    md = markdown.Markdown(extensions=[
        'tables',           # 테이블 지원
        'fenced_code',      # 코드 블록 지원
        'codehilite',       # 코드 하이라이팅
        'toc',              # 목차 생성
        'nl2br',            # 줄바꿈을 <br>로 변환
        'sane_lists',       # 리스트 개선
    ])
    
    html = md.convert(raw_text)
    return html


def extract_toc(raw_text: str) -> str:
    """
    문서에서 목차 추출
    
    Args:
        raw_text: 원본 위키 문법 텍스트
        
    Returns:
        목차 HTML 문자열
    """
    md = markdown.Markdown(extensions=['toc'])
    md.convert(raw_text)
    return md.toc
