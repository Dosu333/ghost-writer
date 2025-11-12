from controller_agent import orchestrator

print("✨ Welcome to the LinkedIn Post Generator! ✨")
print("Share your idea or topic, and watch your post come to life.\n")

prompt = input("📝 Enter your post prompt: ")

result = orchestrator.invoke({
    "messages": [{
        "role": "user",
        "content": prompt
    }]
})

print("✅ Your post is ready!\n")
print("──────────────────────────────")
print("\n💡 Tip: Check the posts folder for your post")
