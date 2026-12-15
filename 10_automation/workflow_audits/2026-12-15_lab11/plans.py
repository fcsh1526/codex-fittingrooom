"""Render the editorial timing records. This does not promote a preview to approved footage."""
from pathlib import Path
import json,hashlib,subprocess as sp,sys
here=Path(__file__).resolve().parent
root=here.parents[2]
tool=root/'11_skills/mira-reel-director/scripts/plan.py'
folder=root/'tmp/mira-lab11/v2'
folder.mkdir(parents=True,exist_ok=True)
sources={'air':'M01/full_edit_v1/wind','shut':'M01/S01_closed_collar_trial_01/source',
         'hello':'M01/full_edit_v1/greeting','shoe':'M03/velvet_light/M03_velvet_motion_take1'}
for label,model,look,goal,edits in [
    ('11A','M01','灰色短外套與黑褲','同一件外套的領口可改變風的印象',[
        (0,56,{'full':('air',14)},'風掀起髮絲，露出內搭'),
        (40,91,{'full':('shut',1)},'立領與俐落髮型'),
        (77,126,{'full':('air',53)},'再看敞領與髮絲'),
        (114,161,{'full':('shut',50)},'穩定下顎線'),
        (151,185,{'full':('air',91)},'最後一陣風'),
        (175,204,{'full':('shut',93)},'把領口恢復立起'),
        (204,276,{'full':('hello',8)},'保留全身比例與招手')]),
    ('11B','M03','酒紅瑪莉珍與深色九分褲','看同一鞋面隨光線改變明度，再辨認錯拍',[
        (0,48,{'full':('shoe',32)},'搭帶與亮暗差'),
        (48,84,{'full':('shoe',80)},'低頭望鞋，呼應深色外套'),
        (84,195,{'base':('shoe',32),'top':('shoe',68),'middle':('shoe',41),'bottom':('shoe',14)},'三排相同鞋面先後變亮'),
        (195,279,{'full':('shoe',152)},'全身與鞋面的明暗關係')])]:
    dest=folder/(label+'.json')
    if not dest.exists():
        sp.run([sys.executable,str(tool),'init',str(dest),'--recipe','sequential_lookbook'],check=True)
    p=json.loads(dest.read_text(encoding='utf-8'))
    p.update(plan_id=label+'-v2',path_base='project',shots=[],transitions=[],assets=[],approvals=[])
    p['weeks']['source']=['2026-W47']
    p['editorial'].update(audience='台灣通勤穿搭讀者',takeaway=goal,visual_theme=look,selection_rationale=goal)
    p['presentation'].update(recipe_id='custom_experiment',recipe_name=label,viewer_mechanism=goal,evidence_status='trial')
    p['models']=[dict(id=model,identity_asset_ids=[])]
    p['looks']=[dict(id='one',model_id=model,wardrobe_summary=look,source_asset_ids=[])]
    n=edits[-1][1]
    p['film'].update(frame_count=n,duration_seconds=n/24)
    p['missing_assets']=['跨週研究沒有排定內容週、發布週或新製授權，待看片。']
    def add(key,kind,path,**extra):
        p['assets'].append(dict(id=key,kind=kind,path=path.relative_to(root).as_posix(),
                                sha256=hashlib.sha256(path.read_bytes()).hexdigest(),**extra))
    add('board','storyboard',here/'README.md')
    add('video','previs',folder/(label+'.mp4'))
    for aid in sorted({item[0] for _,_,inputs,_ in edits for item in inputs.values()}):
        add(aid,'source_clip',root/'10_automation/runs/2026-W47/reels'/(sources[aid]+'.mp4'),
            fps=24,frame_count=241 if aid=='shoe' else 145)
    for i,(a,b,layers,purpose) in enumerate(edits):
        start=edits[i-1][1] if i else 0
        end=edits[i+1][0] if i+1<len(edits) else b
        clips=[dict(panel_id=k,asset_id=aid,source_frames=[j,j+b-a],output_frames=[a,b],
                    reuse_authority=dict(evidence_path=(here/'README.md').relative_to(root).as_posix(),
                    purpose='使用者同意以現有檔案做創意試剪，僅供內部比較')) for k,(aid,j) in layers.items()]
        p['shots'].append(dict(id=f'S{i+1}',look_ids=['one'],frames=[a,b],clothing_purpose=purpose,
            clear_read_intervals=[[start,end]],storyboard_asset_id='board',previs_asset_id='video',
            input_asset_ids=[],scene_reference_asset_ids=[],space_mode='independent',execution_mode='reuse_clip',
            panel_ids=list(layers),clip_inputs=clips))
        if i:
            p['transitions'].append(dict(from_shot=f'S{i}',to_shot=f'S{i+1}',frames=[a,start],
                                         overlap_frames=start-a,method='zip' if start>a else 'cut'))
    dest.write_text(json.dumps(p,indent=2,ensure_ascii=False),encoding='utf-8')
    sp.run([sys.executable,str(tool),'validate',str(dest),'--project-root',str(root)],check=True)
