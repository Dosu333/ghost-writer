EXAMPLE_POSTS = {
    "post_1": """
        Developers could probably be the best event planners if they ever
        decided to switch careers.

        Wait, wait… I know that sounds weird, but walk with me for a second. 😂
        Imagine you’re planning a surprise birthday party for your best friend.
        Now, unless you secretly dislike this friend (👀), you wouldn’t just
        wing it—buying random decorations, cooking whatever pops into your
        head, and praying that everything magically comes together on the big
        day.

        Nope. You’d have a plan. A checklist. A system.
        - The cake must have chocolate frosting (because vanilla is a crime in
        this household).
        - There must be at least 10 ballons (because nine just feels…
        incomplete).
        - The playlist must include their favorite song (because if it doesn’t,
        why even throw the party?).

        Once that’s set, what’s next? You test everything:
        - You find a bakery that actually knows how to make the frosting (and,
        of course, taste-test it—purely for quality control 🧐).
        - You count the balloons (because 9.5 balloons don’t exist).
        - You double-check the playlist (and might even play the whole thing
        just to vibe in advance).

        Now, here’s the kicker: this is exactly how a certain style of
        software development works. It’s called Test-Driven Development (TDD).

        Instead of diving straight into coding and hoping for the best, you
        first write tests that define what success looks like. Then, you write
        just enough code to pass those tests. If something breaks, you know
        exactly what went wrong—long before the "big day" (aka deployment).

        Let me break it down a bit more in TDD terms:
        - Writing the checklist? That’s the Red phase—you write tests first
        before the actual code.
        - Checking things off as you go—getting exactly 10 balloons, only a
        chocolate cake, and that one favorite song? That’s the Green
        phase—writing just enough code to pass the test, nothing extra.
        - Then comes the Refactor phase—where you decide, “You know what? Two
        cakes would be better. And what if we got 20 balloons instead? Maybe
        even helium balloons because, well, floating is fun. Oh, and let’s add
        10 more songs from their favorite artist.” This is where you improve
        things without breaking what already works.

        That’s TDD—iterating and improving while keeping everything functional.

        So yeah, if I can do all this with code, I just might be a badass
        event planner too. 😌 Call me for any event planning gigs—I might just
        blow your mind. 😂😂
    """,
    "post_2": """
        Monoliths Vs Microservices, and That Time We Lost Orders (Oops 😅)

        When we started Boxin Logistics, everything was in one place—one giant
        codebase running everything. It was simple at first. One system to
        rule them all. A monolith.

        Then things got… messy. Orders went missing. Customers paid, but the
        system had amnesia—acting like the money never arrived. Notifications?
        Sometimes they went out, sometimes they took a lunch break. It was
        like running a restaurant where the waiter, cashier, chef, and manager
        were all one person—overworked, confused, and constantly forgetting
        orders.

        So, we switched things up. Enter microservices. Instead of one person
        handling everything, we gave each role to a specialist:
        ✅ Orders had their own system—no more vanishing act.
        ✅ Payments became independent—customers stopped wondering if their
        money got lost in the void.
        ✅ Notifications got their act together—because what’s the point of
        good service if nobody hears about it?

        Suddenly, things worked better. But (and here’s the twist),
        microservices came with their own challenges. More moving parts meant
        more coordination—like running a team instead of a solo act.
        Deployments took extra planning, and debugging became like detective
        work across different services. Tradeoffs.

        Moral of the story?
        Monoliths are like a one-man band—great for starting out, but chaos
        when things get big. Microservices? More like an orchestra—smoother,
        but only if everyone is in sync.

        I put it this way just to show you it is not a one size fits all. The
        best choice depends on factors like team size, scalability needs,
        speed of development, and complexity management.

        At Boxin Logistics, I started out as a one-man band. But as we grew, I
        had to loosen my grip, let things breathe, and allow different
        services (and people) to take ownership.

        So, when people ask: "Should I use a monolith or microservices?"
        I say: Pick your chaos wisely. 😌🎵

        What’s your experience with this? Team Monolith or Team Microservices?
        Let’s talk. 🚀👇🏽
    """,
    "post_3": """
        A crew is only as solid as its softest spot.

        I know this might sound like mafia talk, but I promise you,
        I’m innocent. 😅

        What I’m really trying to say is that to build a great startup and
        product, you need to build a great team.

        But what exactly is a great team?

        Most people might say it’s one filled with senior engineers. You know,
        ex-Microsoft, ex-Google, current JP Morgan. 😂 And yes, that’s
        impressive.

        Who wouldn’t want that level of experience on their team?

        But honestly, that’s not the most important thing.

        What you really need, especially as a startup, are people who believe
        in the vision of what you’re building. Those are the ones who will be
        truly invested. They’ll take ownership not just of the product, but of
        the business itself.

        I remember my team at Boxin Logistics. An engineer would come up and
        say, “I don’t know if this makes sense, but I had this idea and
        thought I’d run it by you.”

        That kind of initiative is priceless.

        The weight of building a startup is already heavy. You don’t want to
        carry the added weight of people who are just there for the clout, the
        paycheck, or to boost their portfolio. You need people who will help
        carry that weight and who won’t buckle when the storms come.

        So how do you spot these kinds of people?

        Honestly, I don’t think there’s a hard and fast rule. But from what
        I’ve seen, the right ones usually ask a lot about the product, the
        customers, and even suggest ideas for improvement during the interview.
        There’s often a spark of excitement in their eyes.

        Do you have any tips for identifying people who are great additions to
        a team?

        In all you do, choose your team wisely. They have the power to make or
        mar you.
    """,
    "post_4": """
        What the heck am I looking at?

    That was the question that ran through my mind not so long ago😅.

    Let me give you a little back story.

    I got pulled into a startup right after they let go of their previous tech
    team. Their biggest complaint?
    🚨 “The product is too slow. We need it to be faster.”
    And I was like: “Bring it on.”

    I took a look at the product and it was actually really slow. They were
    not exaggerating.

    Now, there are a number of reasons apps get slow:
    Bad queries, no caching, blocking operations... the usual suspects.

    But then I saw something that made me freeze.
    All uploaded files were being saved directly on the hosting server.
    I was like: “What the heck am I looking at?”

    And this wasn’t just profile pictures or tiny images.
    These were huge files, hundreds of MBs each.
    And each user? Uploading hundreds of them.
    Now multiply that by 1,000. Or 5,000 users.
    Yeah. You see where this is going. 💣

    How do you avoid a situation like this?
    💡 1. Don’t store files on your hosting server.
    Use scalable storage solutions from day one, E.g AWS S3, Azure Blob,
    Cloudinary, etc.
    These platforms are built to handle file storage efficiently at scale.
    🧠 2. Handle uploads in the background.
    Never block your main thread. Use tools like Celery, Redis, RabbitMQ, or
    BullMQ to queue and process uploads asynchronously.
    🚫 3. Set smart file limits.
    Cap file sizes and total uploads per user. You’re not building Google
    Drive (probably).
    📊 4. Monitor storage and performance.
    Set up alerts and dashboards. Don’t wait until the server collapses to
    realize something’s wrong.

    Believe I know what I went through to correct this issue 😂.
    You don’t want to be busy fixing something you could have just avoided all
    together.

    Do yourself a favor and build smart from the start.
    Your future self (and your infrastructure) will thank you.
    """
}
