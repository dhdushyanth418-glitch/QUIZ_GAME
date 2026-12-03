


import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Little Question for You ❤️",
    page_icon="💗",
    layout="centered"
)

# ---------- PINK WEBSITE DESIGN ----------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffe0ec, #fff0f5);
}

h1, h2, h3, p, label {
    color: #b83268;
    text-align: center;
}

.stButton button {
    background: #ff75a5;
    color: white;
    border-radius: 25px;
    border: none;
    width: 100%;
    padding: 12px;
    font-size: 18px;
}

.stButton button:hover {
    background: #e84d87;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------- QUESTIONS ----------

questions = [
    (
        "1. What's your perfect weekend? 🌸",
        ["Watching movies 🎬", "Going out 🌷",
         "Sleeping all day 😴", "Adventure 🌍"]
    ),
    (
        "2. What makes you smile? 😊",
        ["Funny jokes 😂", "Sweet messages 💌",
         "Surprises 🎁", "Everything ❤️"]
    ),
    (
        "3. Choose your perfect evening 🌙",
        ["Beautiful sunset 🌅", "Music 🎵",
         "Long conversations 💕", "A peaceful walk"]
    ),
    (
        "4. Do you believe in unexpected connections? 💗",
        ["Definitely ❤️", "Maybe 😉", "Not really"]
    )
]


# ---------- SESSION STATE ----------

if "step" not in st.session_state:
    st.session_state.step = -1

if "answers" not in st.session_state:
    st.session_state.answers = []


# ---------- WEBSITE TITLE ----------

st.markdown(
    "<h1>💗 A Little Question for You 💗</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p>Something special is waiting for you...</p>",
    unsafe_allow_html=True
)


# ---------- WELCOME SCREEN ----------

if st.session_state.step == -1:

    st.markdown("""
    <div style="
        background:white;
        padding:35px;
        border-radius:25px;
        box-shadow:0 5px 20px #e9a8c0;
        text-align:center;
    ">
        <h1>Hey You! 🌸</h1>
        <h3>I have a little game for you...</h3>
        <p>Just a few fun questions.</p>
        <p>Nothing difficult, I promise! 😉</p>
        <h2>Are you ready? 💕</h2>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("LET'S PLAY 💗"):
        st.session_state.step = 0
        st.rerun()


# ---------- NORMAL QUESTIONS ----------

elif st.session_state.step < len(questions):

    question, options = questions[st.session_state.step]

    st.progress(
        (st.session_state.step + 1) / (len(questions) + 1)
    )

    st.markdown(f"""
    <div style="
        background:white;
        padding:30px;
        border-radius:25px;
        box-shadow:0 5px 20px #e9a8c0;
        margin:20px 0;
    ">
        <h2>{question}</h2>
    </div>
    """, unsafe_allow_html=True)

    choice = st.radio(
        "Choose your answer:",
        options,
        key=f"question_{st.session_state.step}",
        label_visibility="collapsed"
    )

    if st.button("NEXT 💕"):
        st.session_state.answers.append(choice)
        st.session_state.step += 1
        st.rerun()


# ---------- FINAL QUESTION ----------

else:

    st.progress(1.0)

    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <style>

    body {
        background: transparent;
        font-family: Arial, sans-serif;
        text-align: center;
        overflow: hidden;
    }

    .card {
        background: white;
        padding: 30px 15px;
        border-radius: 25px;
        box-shadow: 0 5px 20px #e9a8c0;
        min-height: 370px;
    }

    h1 {
        color: #c44578;
        font-size: 32px;
    }

    p {
        color: #c44578;
        font-size: 18px;
    }

    button {
        border: none;
        border-radius: 30px;
        padding: 14px 28px;
        font-size: 19px;
        cursor: pointer;
        margin: 12px;
    }

    #yes {
        background: #ff70a0;
        color: white;
    }

    #no {
        background: white;
        color: #c44578;
        border: 2px solid #ff70a0;
        position: relative;
    }

    #result {
        display: none;
    }

    .bigheart {
        font-size: 100px;
        animation: heartbeat 0.8s infinite;
    }

    @keyframes heartbeat {
        0% { transform: scale(1); }
        25% { transform: scale(1.3); }
        50% { transform: scale(1); }
        75% { transform: scale(1.3); }
        100% { transform: scale(1); }
    }

    .floating {
        position: fixed;
        bottom: -50px;
        font-size: 30px;
        animation: floatup 4s linear forwards;
        pointer-events: none;
    }

    @keyframes floatup {
        0% {
            transform: translateY(0) rotate(0deg);
            opacity: 1;
        }
        100% {
            transform: translateY(-650px) rotate(360deg);
            opacity: 0;
        }
    }

    </style>
    </head>

    <body>

    <div class="card" id="question">

        <h1>WAIT... ONE LAST QUESTION! 💗</h1>

        <p>I've been saving this one for last...</p>

        <h1>DO YOU LIKE ME? ❤️</h1>

        <p>Be honest... 🥹</p>

        <button id="yes" onclick="showLove()">
            YES ❤️
        </button>

        <button id="no" onmouseenter="runAway()"
                onclick="runAway()">
            NO 🙈
        </button>

        <p style="font-size:13px;">
            Choose carefully... 😉
        </p>

    </div>

    <div class="card" id="result">

        <h1>OMG!!! 🥹</h1>

        <div class="bigheart">❤️</div>

        <h1>
            OMG, YOU JUST MADE MY ALL DAY!!!!!!
        </h1>

        <p>You have no idea how happy I am! 💗</p>

        <p>Sending you the biggest heart ever! 💕</p>

        <h1>❤️💗❤️💗❤️</h1>

    </div>

    <script>

    function runAway() {

        const no = document.getElementById("no");

        const maxX = Math.max(0,
            window.innerWidth - no.offsetWidth - 20);

        const maxY = Math.max(0,
            window.innerHeight - no.offsetHeight - 20);

        no.style.position = "fixed";
        no.style.left = Math.random() * maxX + "px";
        no.style.top = Math.random() * maxY + "px";
    }

    function showLove() {

        document.getElementById("question").style.display = "none";

        document.getElementById("result").style.display = "block";

        for (let i = 0; i < 35; i++) {

            let heart = document.createElement("div");

            heart.className = "floating";

            heart.innerHTML = ["❤️", "💗", "💕", "💖"][
                Math.floor(Math.random() * 4)
            ];

            heart.style.left = Math.random() * 100 + "vw";
            heart.style.animationDelay = Math.random() * 2 + "s";

            document.body.appendChild(heart);
        }
    }

    </script>

    </body>
    </html>
    """, height=520, scrolling=False)


# ---------- RESTART ----------

if st.session_state.step >= len(questions):

    st.write("")

    if st.button("PLAY AGAIN 🔄"):
        st.session_state.step = -1
        st.session_state.answers = []
        st.rerun()
