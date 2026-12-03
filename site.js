(()=>{
  'use strict';
  const data=window.RESEARCH_DATA,$=id=>document.getElementById(id);
  if(!data)return;
  $('sample-question').textContent=data.example.item.question;
  for(const option of data.example.item.candidate_options){
    const label=document.createElement('label');label.className='answer-option';
    const input=document.createElement('input');input.type='checkbox';input.name='answer';input.value=option.id;
    const text=document.createElement('span'),id=document.createElement('strong');id.textContent=option.id+'. ';
    text.append(id,document.createTextNode(option.text));label.append(input,text);$('sample-options').append(label);
  }
  $('example-form').addEventListener('submit',event=>{
    event.preventDefault();const chosen=[...document.querySelectorAll('input[name="answer"]:checked')].map(x=>x.value).sort();
    const feedback=$('example-feedback');
    if(chosen.length!==2){feedback.dataset.correct='false';feedback.textContent='Choose exactly two edits to compare your response with the published key.';return;}
    const correct=JSON.stringify(chosen)===JSON.stringify([...data.example.item.answer_key].sort());feedback.dataset.correct=String(correct);
    feedback.textContent=(correct?'Your selection matches the published key: A and B. ':'The published key is A and B. ')+
      'A repairs the audience; B restores the source boundary. C changes an already-satisfied output format. D replaces recommendations with a summary, changing the task.';
  });
  $('reset-example').addEventListener('click',()=>{$('example-form').reset();$('example-feedback').textContent='';});
  const stages={
    outcomes:['Teacher-reviewed inputs','Decide what understanding matters.','Confirm a course-grounded learning outcome before generating a question. A single item samples a bounded part of that outcome.','Use TACOS to organise and revise prompts for a stated purpose and context.'],
    relations:['Course-grounded knowledge','Choose a relation that supports a judgment.','Identify concepts, their roles and the relations that learners need to understand. Relation records are tied to course content.','Task, Audience, Context, Output and Sources are coordinated components with distinct roles.'],
    scenario:['Conditions for a decision','Give the judgment something concrete to act on.','Provide a short scenario containing the relevant constraints. Supply case facts without defining away the distinction being assessed.','A library needs recommendations for supervisors, using only a survey, in a two-column table.'],
    focus:['A bounded assessment target','Specify what the learner must decide.','Focus one item on a meaningful judgment. Preserve the target distinction while providing context and excluding unrelated demands.','Repair the audience and sources while preserving the task, context and output. Independent prompt composition is outside this item.'],
    response:['Evidence-guided response design','Choose a response that reveals the judgment.','Use a suitable objective response structure, then review alignment, the key, alternatives and unintended clues. Structural checks do not establish semantic validity.','Multiple selection accepts both local repairs. Alternatives change requirements that are already satisfied.']
  };
  const stepButtons=[...document.querySelectorAll('[data-step]')];
  function showStep(button){
    const s=stages[button.dataset.step];for(const b of stepButtons){b.setAttribute('aria-selected',String(b===button));b.tabIndex=b===button?0:-1;}
    $('method-kicker').textContent=s[0];$('method-title').textContent=s[1];$('method-description').textContent=s[2];$('method-example').textContent=s[3];$('method-panel').setAttribute('aria-labelledby',button.id);
  }
  for(const b of stepButtons)b.addEventListener('click',()=>showStep(b));
  function tabKeys(buttons,activate){for(const button of buttons)button.addEventListener('keydown',event=>{const i=buttons.indexOf(button);let next;if(['ArrowRight','ArrowDown'].includes(event.key))next=(i+1)%buttons.length;else if(['ArrowLeft','ArrowUp'].includes(event.key))next=(i-1+buttons.length)%buttons.length;else if(event.key==='Home')next=0;else if(event.key==='End')next=buttons.length-1;else return;event.preventDefault();activate(buttons[next]);buttons[next].focus();});}
  tabKeys(stepButtons,showStep);
  $('baseline-prompt').textContent=data.baseline_prompt;$('workflow-prompt').textContent=data.workflow_system_prompt;
  for(const b of document.querySelectorAll('[data-copy]'))b.addEventListener('click',async()=>{
    const kind=b.dataset.copy,status=$('copy-'+kind),text=kind==='baseline'?data.baseline_prompt:data.workflow_system_prompt;
    try{if(!navigator.clipboard)throw Error('Clipboard unavailable');await navigator.clipboard.writeText(text);status.textContent=kind==='baseline'?'Copied the complete baseline user message.':'Copied the complete workflow system prompt. The reviewed input payload and response schema are separate.';}
    catch{status.textContent='Clipboard access is unavailable. Select and copy the prompt text below.';if(kind==='workflow')$('workflow-prompt').closest('details').open=true;}
  });
  const courseButtons=[...document.querySelectorAll('[data-course]')];
  function showCourse(button){
    const result=data.results[button.dataset.course];
    for(const b of courseButtons){b.setAttribute('aria-selected',String(b===button));b.tabIndex=b===button?0:-1;}
    $('results-panel').setAttribute('aria-labelledby',button.id);$('workflow-mean').textContent=result.workflow.toFixed(2);$('baseline-mean').textContent=result.baseline.toFixed(2);
    $('workflow-bar').style.width=(result.workflow/5*100)+'%';$('baseline-bar').style.width=(result.baseline/5*100)+'%';
    $('quality-difference').textContent='+'+(result.workflow-result.baseline).toFixed(2)+' points';
    $('paired-direction').textContent='Six of seven paired learning outcomes favoured the workflow; one tied.';
    $('agreement-note').textContent='Absolute agreement remained low: ordinal Krippendorff’s alpha for '+result.label+' design quality was '+result.alpha+'.';
  }
  for(const b of courseButtons)b.addEventListener('click',()=>showCourse(b));tabKeys(courseButtons,showCourse);showCourse(courseButtons[0]);
})();
