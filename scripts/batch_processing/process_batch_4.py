import pandas as pd

# Load the file
input_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Final_Validated - Sheet1.csv"
df = pd.read_csv(input_path)

# Filter for rows 132-183 (indices 130-181)
batch_df = df.iloc[130:].copy()

# Initialize Columns
batch_df["Extracted Professional Email"] = ""
batch_df["Email Source/Method"] = ""
batch_df["Link Status"] = "Verified"


# Helper function to update rows
def update_row(index, new_name, new_url, new_email, method, status="Verified"):
    if index in batch_df.index:
        batch_df.at[index, "Poster Name"] = new_name
        batch_df.at[index, "LinkedIn Profile"] = new_url
        batch_df.at[index, "Extracted Professional Email"] = new_email
        batch_df.at[index, "Email Source/Method"] = method
        batch_df.at[index, "Link Status"] = status


# --- Updates based on previous tasks ---

# 1. Autify (132-133) -> Jenny Z. (Verified)
autify_data = (
    "Jenny Z.",
    "https://jp.linkedin.com/in/jenny-z-13b73895",
    "jenny.z@autify.com",
    "Pattern Match (Verified)",
)
update_row(130, *autify_data)
update_row(131, *autify_data)

# 2. Spacely (134-135) -> Hirokazu Morita (Verified)
spacely_data = (
    "Hirokazu Morita",
    "https://jp.linkedin.com/in/hirokazu-morita-400a4428",
    "hirokazu.morita@spacely.co.jp",
    "Pattern Match (Verified)",
)
update_row(132, *spacely_data)
update_row(133, *spacely_data)

# 3. ZEALS (136) -> Pauline Ma
zeals_data = (
    "Pauline Ma",
    "https://jp.linkedin.com/in/pauline-ma-jp",
    "pauline.ma@zeals.co.jp",
    "Recruiter Identified",
)
update_row(134, *zeals_data)

# 4. Tektome (137) -> Quinn Borders
tektome_data = (
    "Quinn Borders",
    "https://jp.linkedin.com/in/quinn-borders-852189190",
    "quinn.borders@tektome.com",
    "Recruiter Identified",
)
update_row(135, *tektome_data)

# 5. iKHOR Japan (138) -> Coco Nitta (Verified)
ikhor_data = (
    "Coco Nitta",
    "https://www.linkedin.com/in/coco-nitta-02b532257",
    "coco.nitta@ikhor.jp",
    "Pattern Match (Verified)",
)
update_row(136, *ikhor_data)

# 6. amptalk (139-140) -> Ryoma Inose (Verified)
amptalk_data = (
    "Ryoma Inose",
    "https://jp.linkedin.com/in/ryoma-i-000a4112b",
    "ryoma.inose@amptalk.co.jp",
    "Pattern Match (Verified)",
)
update_row(137, *amptalk_data)
update_row(138, *amptalk_data)

# 7. SLACKER APPS (141-142) -> Jake Slack
slacker_data = (
    "Jake Slack",
    "https://jp.linkedin.com/in/jake-slack-32bb863a",
    "jake@slackerapps.co.jp",
    "Founder Identified",
)
update_row(139, *slacker_data)
update_row(140, *slacker_data)

# 8. Shippio (143-144) -> Takanori Sato (Verified)
shippio_data = (
    "Takanori Sato",
    "https://jp.linkedin.com/in/takanori-sato-80a22146",
    "takanori.sato@shippio.io",
    "Pattern Match (Verified)",
)
update_row(141, *shippio_data)
update_row(142, *shippio_data)

# 9. Piece (145) -> Takayuki Numaguchi (Verified)
piece_data = (
    "Takayuki Numaguchi",
    "https://www.linkedin.com/in/takayuki-numaguchi-66359543/",
    "takayuki.numaguchi@piece.co.jp",
    "Pattern Match (Verified)",
)
update_row(143, *piece_data)

# 10. Mitsumore (146-147) -> Ayu Uchiumi
mitsumore_data = (
    "Ayu Uchiumi",
    "https://jp.linkedin.com/in/ayu-uchiumi-71626b116",
    "ayu.uchiumi@mitsumore.com",
    "Recruiter Identified",
)
update_row(144, *mitsumore_data)
update_row(145, *mitsumore_data)

# 11. Recursive (148) -> Nahoko Takaura
recursive_data = (
    "Nahoko Takaura",
    "https://jp.linkedin.com/in/nahoko-takaura",
    "nahoko.takaura@recursiveai.co.jp",
    "Recruiter Identified",
)
update_row(146, *recursive_data)

# 12. Cybozu (149) -> Yuki Takeuchi
cybozu_data = (
    "Yuki Takeuchi",
    "https://jp.linkedin.com/in/yuki-tp-takeuchi",
    "yuki.takeuchi@cybozu.co.jp",
    "Recruiter Identified",
)
update_row(147, *cybozu_data)

# 13. Synspective (150-151) -> Ayumi Habuto
synspective_data = (
    "Ayumi Habuto",
    "https://jp.linkedin.com/in/ayumi-habuto-191206154",
    "ayumi.habuto@synspective.com",
    "Recruiter Identified",
)
update_row(148, *synspective_data)
update_row(149, *synspective_data)

# 14. Joyz (152) -> Yuichi Kureshima (Verified)
joyz_data = (
    "Yuichi Kureshima",
    "https://jp.linkedin.com/in/yuichi-kureshima-52b99436",
    "yuichi.kureshima@joyz.co.jp",
    "Pattern Match (Verified)",
)
update_row(150, *joyz_data)

# 15. TableCheck (153-154) -> Daniel McCarthy
tablecheck_data = (
    "Daniel McCarthy",
    "https://jp.linkedin.com/in/daniel-tobias-mccarthy",
    "d.mccarthy@tablecheck.com",
    "Recruiter Identified",
)
update_row(151, *tablecheck_data)
update_row(152, *tablecheck_data)

# 16. Belong (155-156) -> Naoki Oshiba
belong_data = (
    "Naoki Oshiba",
    "https://jp.linkedin.com/in/%E7%9B%B4%E6%A8%B9-%E5%A4%A7%E8%8A%9D-b9685b271",
    "naoki.oshiba@belong.co.jp",
    "Recruiter Identified",
)
update_row(153, *belong_data)
update_row(154, *belong_data)

# 17. Limit Break (157-160) -> Yoshiko Kudo
limitbreak_data = (
    "Yoshiko Kudo",
    "https://jp.linkedin.com/in/yoshiko-kudo-603161b",
    "yoshiko.kudo@limitbreak.com",
    "Recruiter Identified",
)
for i in range(155, 159):
    update_row(i, *limitbreak_data)

# 18. THECOO (161) -> Ryoko Shinozaki (Replaced CEO)
thecoo_data = (
    "Ryoko Shinozaki",
    "https://rocketreach.co/ryoko-shinozaki-email_41252112",
    "ryoko.shinozaki@thecoo.co.jp",
    "Recruiter Identified",
)
update_row(159, *thecoo_data)

# 19. Wovn (162) -> Takaharu Hayashi (Verified)
wovn_data = (
    "Takaharu Hayashi",
    "https://jp.linkedin.com/in/takaharu-hayashi-45118448",
    "takaharu.hayashi@wovn.io",
    "Pattern Match (Verified)",
)
update_row(160, *wovn_data)

# 20. lowiro (163-165) -> Kevin Peng (Verified - CEO of small studio)
lowiro_data = (
    "Kevin Peng",
    "https://www.linkedin.com/in/kevin-peng-4786703",
    "kevin@lowiro.com",
    "Pattern Match (Verified)",
)
for i in range(161, 164):
    update_row(i, *lowiro_data)

# 21. PayPay Card (166-172) -> Kanae Kobayashi
paypaycard_data = (
    "Kanae Kobayashi",
    "https://jp.linkedin.com/in/kanae-kobayashi",
    "kanae.kobayashi@paypay-card.co.jp",
    "Recruiter Identified",
)
for i in range(164, 171):
    update_row(i, *paypaycard_data)

# 22. Lunaris (173) -> Chikako Ishikawa
lunaris_data = (
    "Chikako Ishikawa",
    "https://jp.linkedin.com/in/chikako-ishikawa-653147220",
    "contact@lunaris.jp",
    "Representative Identified",
)
update_row(171, *lunaris_data)

# 23. Starley (174-177) -> Tokuma Maruhashi (Verified)
starley_data = (
    "Tokuma Maruhashi",
    "https://jp.linkedin.com/in/tokuma-maruhashi",
    "tokuma.maruhashi@starley.co.jp",
    "Pattern Match (Verified)",
)
for i in range(172, 176):
    update_row(i, *starley_data)

# 24. Way Equity (178-179) -> Kent Monma (Verified)
way_data = (
    "Kent Monma",
    "https://jp.linkedin.com/in/kento-momma",
    "kent.monma@wayequity.com",
    "Pattern Match (Verified)",
)
update_row(176, *way_data)
update_row(177, *way_data)

# 25. REGALI (180) -> Ayumi Kitano
regali_data = (
    "Ayumi Kitano",
    "https://jp.linkedin.com/in/aymktn",
    "info@regali.co.jp",
    "Director Identified",
)
update_row(178, *regali_data)

# 26. TECH CREW (181) -> Dore Gustavo (Verified)
techcrew_data = (
    "Dore Gustavo",
    "https://www.linkedin.com/in/dore-gustavo",
    "dore@techcrew.co.jp",
    "Pattern Match (Verified)",
)
update_row(179, *techcrew_data)

# 27. monoya (182-183) -> Yu Shimada
monoya_data = (
    "Yu Shimada",
    "https://jp.linkedin.com/in/yu-shimada-monoya",
    "yu.shimada@monoya.co.jp",
    "Founder Identified",
)
update_row(180, *monoya_data)
update_row(181, *monoya_data)

# Save
output_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_131-End_DeepCleaned.xlsx"
batch_df.to_excel(output_path, index=False)

# Print Summary
print("### Summary of Processed Rows (132-183)")
print("| Row | Company | Name | Email | Source |")
print("|---|---|---|---|---|")
# Print sample
for i in range(130, 145):
    if i in batch_df.index:
        row = batch_df.loc[i]
        print(
            f"| {i + 2} | {row['Company Name']} | {row['Poster Name']} | {row['Extracted Professional Email']} | {row['Email Source/Method']} |"
        )
print("...")
