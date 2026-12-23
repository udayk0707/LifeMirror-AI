from datetime import date,timedelta
from db import init,register,login,add,entries
init()
email='demo@lifemirror.local';password='Demo@12345'
u=login(email,password)
if not u:
 uid=register(email,'Aarav',password)
 if not uid:raise RuntimeError('Demo account could not be created')
else:uid=u['id']
if entries(uid):print('Demo data already exists; nothing added.');quit()
themes=[
 ('work','I struggled with a difficult bug at work today. I tried to solve everything alone and got frustrated.'),
 ('work','I asked a teammate for help with the bug. Talking it through helped us solve it faster.'),
 ('confidence','I felt nervous speaking during our team meeting and stayed quiet even though I had an idea.'),
 ('habits','I planned to study after work but spent the evening scrolling on my phone.'),
 ('family','I called my sister today. Sharing what was bothering me helped me feel less overwhelmed.'),
 ('work','I broke a complex task into three small steps and finished the first part successfully.'),
 ('confidence','I practiced explaining my project aloud for ten minutes. It felt awkward but useful.'),
 ('habits','I went for a short walk after dinner and slept earlier than usual.'),
 ('work','A deadline made me anxious. Writing a checklist helped me decide what to do first.'),
 ('confidence','I shared an idea in a meeting today. My teammates asked questions and I answered most of them.'),
 ('habits','I missed my study plan again. I think starting with twenty minutes may be more realistic.'),
 ('family','I had a disagreement with a friend. Listening before responding made the conversation calmer.'),
 ('work','I encountered a similar technical issue today and asked for help earlier instead of waiting hours.'),
 ('confidence','I practiced my presentation with a friend and used their feedback to simplify two slides.'),
 ('habits','I completed twenty minutes of learning before dinner. A small goal felt manageable.'),
]
start=date.today()-timedelta(days=44)
for i in range(45):
 category,base=themes[i%len(themes)]
 suffix=[' I want to remember what worked.',' Tomorrow I will try one small improvement.',' I am learning to be patient with myself.'][i%3]
 add(uid,(start+timedelta(days=i)).isoformat(),base+suffix)
print(f'Created 45 fictional entries for {email}. Demo password: {password}')
