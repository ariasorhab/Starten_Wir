"""Inline teaching diagrams for the lesson 5 visual exercises."""

FRIDGE_ART = '''
<svg xmlns="http://www.w3.org/2000/svg" class="scene-art" viewBox="0 0 620 330"
     role="img" aria-label="An open fridge with six numbered food groups">
  <rect x="3" y="3" width="614" height="324" rx="26" fill="#f3eadc"/>
  <path d="M37 289h547" stroke="#dacdbb" stroke-width="2" stroke-linecap="round"/>
  <ellipse cx="314" cy="298" rx="266" ry="15" fill="#e1d3bf"/>

  <!-- Fridge shell, shelves, and open door. -->
  <path d="M86 287v11h26v-11m300 0v11h26v-11" fill="none" stroke="#193d35"
        stroke-width="8" stroke-linejoin="round"/>
  <rect x="70" y="17" width="383" height="276" rx="24" fill="#d2e7db" stroke="#193d35" stroke-width="4"/>
  <rect x="87" y="33" width="349" height="244" rx="14" fill="#b9d8c8" stroke="#193d35" stroke-width="3"/>
  <rect x="99" y="42" width="325" height="225" rx="8" fill="#fff8e9"/>
  <path d="M102 57v196m320-196v196" stroke="#e5d7c3" stroke-width="3"/>
  <path d="M449 34 541 48q18 3 19 21l8 204q0 17-17 16l-102-11z" fill="#a5cdbb"
        stroke="#193d35" stroke-width="4" stroke-linejoin="round"/>
  <path d="M462 51 536 61q10 2 11 14l6 187q0 12-10 11l-81-7z" fill="#e7f2e7"
        stroke="#547c6e" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M476 119l66 7v15l-66-7zm0 69l68 6v15l-68-6zm0 56l70 5v15l-70-5z"
        fill="#c6ddd0" stroke="#547c6e" stroke-width="2" stroke-linejoin="round"/>
  <path d="M529 81l1 20" fill="none" stroke="#547c6e" stroke-width="5" stroke-linecap="round"/>
  <path d="M98 109h327v8H98zm0 82h327v8H98zm0 74h327v6H98z" fill="#b0cfbf"
        stroke="#547c6e" stroke-width="2" stroke-linejoin="round"/>

  <g stroke="#193d35" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">
    <!-- 1. Two juice bottles. -->
    <path d="M155 51h16v13q11 6 11 15v25q0 4-4 4h-30q-4 0-4-4V79q0-9 11-15z" fill="#ec9855"/>
    <path d="M150 80h26v18h-26z" fill="#ffe2a6" stroke="none"/>
    <path d="M154 45h18v10h-18z" fill="#cc6a45"/>
    <path d="M150 70v6" stroke="#ffe0a2" stroke-width="2"/>
    <path d="M202 50h15v14q11 7 11 15v25q0 4-4 4h-29q-4 0-4-4V79q0-8 11-15z" fill="#a94d68"/>
    <path d="M197 80h25v18h-25z" fill="#f9d1c9" stroke="none"/>
    <path d="M201 44h17v10h-17z" fill="#a94d68"/>
    <path d="M197 70v6" stroke="#f8c7c7" stroke-width="2"/>

    <!-- 2. A gable-top milk carton. -->
    <path d="M315 66h42v42h-42z" fill="#faf2dc"/>
    <path d="M357 66l12-10v46l-12 6z" fill="#86bfae"/>
    <path d="M315 66l9-13h34l-1 13z" fill="#d2e8dd"/>
    <path d="M357 66l1-13 11 3z" fill="#639d8d"/>
    <path d="M324 53v-7h34v7z" fill="#faf2dc"/>
    <path d="M315 87h42v21h-42z" fill="#83b9aa" stroke="none"/>
    <path d="M315 87h42m0-21v42" fill="none"/>
    <path d="M336 71c-3 5-6 7-6 10a6 6 0 0 0 12 0c0-3-3-5-6-10z" fill="#83b9aa" stroke="none"/>

    <!-- 3. Three individually outlined pears. -->
    <path d="M158 148q3-10 11-10t12 10q2 6 7 14 8 15-1 24-5 5-16 5t-17-5q-10-10-2-24 4-7 6-14z" fill="#c5ca69"/>
    <path d="M169 138q0-6 4-9m-3 9q7-7 13-6" fill="none"/>
    <path d="M201 151q3-10 11-10t11 10q1 7 7 14 7 13-2 22-4 4-14 4t-15-4q-9-9-2-22 3-7 4-14z" fill="#dcc66c"/>
    <path d="M212 141q0-5-4-9m5 9q5-6 11-5" fill="none"/>
    <path d="M244 148q2-9 10-9t11 10q2 7 7 14 7 13-1 23-5 5-15 5t-16-5q-9-10-2-23 4-7 6-15z" fill="#afc071"/>
    <path d="M254 139q-1-5 4-10m-3 10q6-5 12-3" fill="none"/>

    <!-- 4. A rectangular butter dish with a lid and knob. -->
    <path d="M313 178v-11q0-9 9-9h42q9 0 9 9v11z" fill="#f1ca6d"/>
    <path d="M334 157v-5q0-3 3-3h12q3 0 3 3v5" fill="#ffe5a0"/>
    <path d="M318 171h50" stroke="#d59d49" stroke-width="2"/>
    <rect x="304" y="178" width="78" height="11" rx="4" fill="#ffe5a0"/>

    <!-- 5. One cheese wedge. -->
    <path d="M153 243l46-32 44 31-37 12z" fill="#ffe2a0"/>
    <path d="M153 243l53 11 37-12v13l-37 10-53-10z" fill="#efa94f"/>
    <path d="M206 254v11" fill="none"/>
    <ellipse cx="194" cy="237" rx="7" ry="4" fill="#e2a04b" stroke="none"/>
    <ellipse cx="208" cy="228" rx="5" ry="3" fill="#e2a04b" stroke="none"/>
    <ellipse cx="216" cy="244" rx="5" ry="3" fill="#e2a04b" stroke="none"/>

    <!-- 6. Four separate eggs in a tray. -->
    <path d="M295 247q0-6 8-7h77q9 0 10 5l-4 18h-87z" fill="#bd7868"/>
    <path d="M299 243q0-20 10-20t10 20q0 7-10 7t-10-7z" fill="#fff1d2"/>
    <path d="M321 241q0-21 10-21t10 21q0 8-10 8t-10-8z" fill="#efc7a2"/>
    <path d="M343 242q0-20 10-20t10 20q0 8-10 8t-10-8z" fill="#fff1d2"/>
    <path d="M365 243q0-20 10-20t10 20q0 7-10 7t-10-7z" fill="#efc7a2"/>
    <path d="M294 247h98l-6 13h-86z" fill="#df9c88"/>
    <path d="M316 255h8m14 0h8m14 0h8" stroke="#a96058" stroke-width="2"/>
  </g>

  <g stroke="#193d35" stroke-width="2" stroke-linecap="round">
    <path d="M131 76h10m246 0h-14M131 160h16m240 0h-12M131 238h24m246-5h-15"/>
  </g>
  <g fill="#193d35" stroke="#fff8e9" stroke-width="2">
    <circle cx="119" cy="76" r="13"/><circle cx="400" cy="76" r="13"/>
    <circle cx="119" cy="160" r="13"/><circle cx="400" cy="160" r="13"/>
    <circle cx="119" cy="238" r="13"/><circle cx="410" cy="233" r="13"/>
  </g>
  <g fill="#ffffff" font-family="Arial, sans-serif" font-size="15" font-weight="700"
     text-anchor="middle" direction="ltr">
    <text x="119" y="81">1</text><text x="400" y="81">2</text>
    <text x="119" y="165">3</text><text x="400" y="165">4</text>
    <text x="119" y="243">5</text><text x="410" y="238">6</text>
  </g>
</svg>
'''

TABLE_ART = '''
<svg xmlns="http://www.w3.org/2000/svg" class="scene-art" viewBox="0 0 620 330"
     role="img" aria-label="An overhead table setting with five numbered objects">
  <rect x="3" y="3" width="614" height="324" rx="26" fill="#f1d8cc"/>
  <path d="M24 28h572M24 303h572" stroke="#e4bfb0" stroke-width="2" stroke-linecap="round"/>
  <rect x="71" y="37" width="478" height="258" rx="49" fill="#d2a183" opacity=".23"/>
  <rect x="69" y="30" width="478" height="258" rx="48" fill="#f4e4b7" stroke="#c89563" stroke-width="2"/>
  <rect x="79" y="40" width="458" height="238" rx="39" fill="none" stroke="#b48b60"
        stroke-width="2" stroke-dasharray="3 5"/>

  <!-- 1. Plate and ceramic trim. -->
  <circle cx="319" cy="180" r="99" fill="#caa576" opacity=".34"/>
  <circle cx="314" cy="171" r="99" fill="#fff9ed" stroke="#193d35" stroke-width="4"/>
  <circle cx="314" cy="171" r="86" fill="none" stroke="#73a99b" stroke-width="2"/>
  <circle cx="314" cy="171" r="68" fill="#e4eee3" stroke="#326657" stroke-width="2.5"/>
  <circle cx="314" cy="171" r="58" fill="#fff9ed" stroke="#c6dbcd" stroke-width="2"/>
  <path d="M246 126a81 81 0 0 1 36-32m70 159a83 83 0 0 0 24-17"
        fill="none" stroke="#c6dbcd" stroke-width="3" stroke-linecap="round"/>

  <!-- 2. Fork. -->
  <path d="M160 104v28q0 15 13 19v69q0 5 5 5h4q5 0 5-5v-69q13-4 13-19v-28h-7v25h-6v-25h-7v25h-6v-25h-7v25h-1v-25z"
        transform="translate(2 2)" fill="#b89b72" opacity=".24"/>
  <path d="M159 99q0-3 3-3t3 3v27h5V99q0-3 3-3t3 3v27h5V99q0-3 3-3t3 3v27h5V99q0-3 3-3t3 3v33q0 12-13 17v71q0 6-6 6t-6-6v-71q-14-5-14-17z"
        fill="#86b4a9" stroke="#193d35" stroke-width="3" stroke-linejoin="round"/>
  <path d="M179 155v62" stroke="#c9e6d9" stroke-width="2.5" stroke-linecap="round"/>

  <!-- 3. Knife with cutting edge and handle. -->
  <path d="M441 106q0-8 8-8h2v72h-20v-28q0-25 10-36z"
        fill="#dceae3" stroke="#193d35" stroke-width="3" stroke-linejoin="round"/>
  <path d="M438 150v-7q0-17 6-27" fill="none" stroke="#8ebaae" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M431 169h20v48q0 8-10 8t-10-8z" fill="#80b1a3" stroke="#193d35" stroke-width="3"/>
  <circle cx="441" cy="182" r="2" fill="#326657"/><circle cx="441" cy="211" r="2" fill="#326657"/>

  <!-- 4. Drinking glass seen from above. -->
  <circle cx="497" cy="87" r="38" fill="#aecab8" opacity=".36"/>
  <circle cx="492" cy="82" r="38" fill="#ebf5ea" stroke="#193d35" stroke-width="3.5"/>
  <circle cx="492" cy="82" r="28" fill="#a7d8cb" stroke="#5d9788" stroke-width="2"/>
  <circle cx="492" cy="82" r="18" fill="#c4e6d7" stroke="#79b5a3" stroke-width="2"/>
  <path d="M470 66a28 28 0 0 1 26-11m15 43a26 26 0 0 0 6-14"
        fill="none" stroke="#faf9ed" stroke-width="3" stroke-linecap="round"/>

  <!-- 5. Folded fabric napkin. -->
  <path d="M86 222l48-15 27 68-48 18z" fill="#ad755d" opacity=".28"/>
  <path d="M83 218l47-15 27 68-47 18z" fill="#bd697d" stroke="#4f3840"
        stroke-width="3" stroke-linejoin="round"/>
  <path d="M83 218l47-15-8 54z" fill="#df9da5" stroke="#4f3840"
        stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M110 279l38-14m-29-12 11-42" fill="none" stroke="#f3bfc1" stroke-width="2" stroke-linecap="round"/>

  <g fill="none" stroke="#193d35" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M313 60v10M125 131h23m314 28h46l13-10M528 65l21-18h12M66 248l20-2"/>
  </g>
  <g fill="#193d35" stroke="#fff9ed" stroke-width="2">
    <circle cx="313" cy="48" r="14"/><circle cx="112" cy="131" r="14"/>
    <circle cx="532" cy="146" r="14"/><circle cx="573" cy="47" r="14"/>
    <circle cx="53" cy="249" r="14"/>
  </g>
  <g fill="#ffffff" font-family="Arial, sans-serif" font-size="16" font-weight="700"
     text-anchor="middle" direction="ltr">
    <text x="313" y="54">1</text><text x="112" y="137">2</text>
    <text x="532" y="152">3</text><text x="573" y="53">4</text>
    <text x="53" y="255">5</text>
  </g>
</svg>
'''
