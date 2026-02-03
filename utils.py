from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_community.utilities import WikipediaAPIWrapper


def generate_script(subject, video_length, creativity):
    title_template = ChatPromptTemplate.from_messages(
        [
            (
                "human",
                "請為'{subject}'這個主題的影片想一個吸引人的標題"
            )
        ]
    )

    script_template = ChatPromptTemplate.from_messages(
        [
            (
                "human",
                """你是一位短影片頻道的創作者。請根據以下標題和相關資訊，幫短影片寫一個影片腳本：
                影片標題：{title}，影片長度：{duration}分鐘。請盡量讓腳本長度符合影片長度需求。  
            
                腳本要求：
                1. 開頭要吸引觀眾注意，抓住目光。
                2. 中間提供實用小知識或重點資訊。
                3. 結尾要有小驚喜或亮點，讓人印象深刻。  
            
                腳本格式請依照【開頭、中間、結尾】分段呈現。  
                整體風格盡量輕鬆有趣，貼近年輕族群。  
            
                腳本內容可以參考以下維基百科搜尋資訊，但只取相關部分，不相關的可以忽略：
                ```{wikipedia_search}```"""
            )
        ]
    )

    search = WikipediaAPIWrapper(lang="zh-tw")
    search_result = search.run(subject)

    llm = ChatOpenAI(temperature=creativity)

    title_chain = title_template | llm
    script_chain = script_template | llm

    title = title_chain.invoke({
        "subject": subject
    }).content

    script = script_chain.invoke({
        "title": title,
        "duration": video_length,
        "wikipedia_search": search_result
    }).content

    return search_result, title, script
