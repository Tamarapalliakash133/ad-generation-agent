from crewai import Agent

def setup_agents():
    data_collector = Agent(
        role="Ad Data Collector",
        goal="Fetch high-performing ads",
        backstory="Expert in scraping ad platforms"
    )

    insight_finder = Agent(
        role="Market Analyst",
        goal="Identify patterns in ads",
        backstory="Understands human psychology"
    )

    copy_writer = Agent(
        role="Ad Copywriter",
        goal="Write persuasive scripts",
        backstory="Creative marketing expert"
    )

    video_maker = Agent(
        role="Video Generator",
        goal="Create engaging ad videos",
        backstory="Multimedia specialist"
    )

    return [data_collector, insight_finder, copy_writer, video_maker]