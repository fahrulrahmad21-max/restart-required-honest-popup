LINE = "Restart required: I let you click 'Remind me later' 14 times, then chose your unsaved presentation, 40 tabs, and a 9:00 deadline to announce that later is now."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
