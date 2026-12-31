// Theme switch + resume upload interactions
const themeToggle = document.getElementById('themeToggle');
const themeIcon = document.getElementById('themeIcon');
const savedTheme = localStorage.getItem('skillgap-theme');
if (savedTheme === 'light') document.body.classList.add('light-theme');
function updateThemeIcon(){ if(themeIcon) themeIcon.textContent = document.body.classList.contains('light-theme') ? '☀' : '☾'; }
updateThemeIcon();
if(themeToggle) themeToggle.addEventListener('click', () => {
  document.body.classList.toggle('light-theme');
  const theme = document.body.classList.contains('light-theme') ? 'light' : 'dark';
  localStorage.setItem('skillgap-theme', theme); updateThemeIcon();
});
const resumeInput=document.getElementById('resume'), dropZone=document.getElementById('dropZone'),
fileInfo=document.getElementById('fileInfo'), fileName=document.getElementById('fileName'),
removeFile=document.getElementById('removeFile'), analyzeButton=document.getElementById('analyzeButton'),
uploadForm=document.getElementById('uploadForm');
function resetFile(){if(fileName)fileName.textContent='';if(fileInfo)fileInfo.style.display='none';if(analyzeButton)analyzeButton.disabled=true;}
function validateFile(file){
 if(!file)return;
 const pdf=file.type==='application/pdf'||file.name.toLowerCase().endsWith('.pdf');
 if(!pdf){alert('Please upload a PDF file only.');resumeInput.value='';resetFile();return;}
 if(file.size>5*1024*1024){alert('File size must be 5 MB or less.');resumeInput.value='';resetFile();return;}
 fileName.textContent=file.name;fileInfo.style.display='flex';analyzeButton.disabled=false;
}
if(resumeInput)resumeInput.addEventListener('change',e=>validateFile(e.target.files[0]));
if(removeFile)removeFile.addEventListener('click',()=>{resumeInput.value='';resetFile();});
if(dropZone){
 dropZone.addEventListener('dragover',e=>{e.preventDefault();dropZone.classList.add('dragover');});
 dropZone.addEventListener('dragleave',()=>dropZone.classList.remove('dragover'));
 dropZone.addEventListener('drop',e=>{e.preventDefault();dropZone.classList.remove('dragover');const file=e.dataTransfer.files[0];if(file){const dt=new DataTransfer();dt.items.add(file);resumeInput.files=dt.files;validateFile(file);}});
}
if(uploadForm)uploadForm.addEventListener('submit',e=>{
 if(!resumeInput||!resumeInput.files.length){e.preventDefault();alert('Please select your resume PDF first.');return;}
 analyzeButton.disabled=true;analyzeButton.querySelector('span').textContent='Analyzing your resume...';
});
