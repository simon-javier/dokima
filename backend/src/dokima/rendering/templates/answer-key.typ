// Exam template.
// Receives the serialized ExamQuestions JSON via `sys.inputs.exam`.

#let exam = json(bytes(sys.inputs.exam))
#let choice-labels = ("A", "B", "C", "D")
#let answer(value) = text(fill: red)[#value]

#let bool-to-str(b) = if b { "True" } else { "False" }

#set document(title: "Answer Key")
#set page(paper: "a4", margin: 2cm)
#set text(size: 11pt)

#if exam.mcqs.len() > 0 [
  = Multiple Choice

  #for (i, item) in exam.mcqs.enumerate() [
    *#(i + 1).* #item.question

    #for (j, choice) in item.choices.enumerate() [
      #if choice == item.answer [
        #answer(text([#choice-labels.at(j). #choice]))
      ] else [
        #choice-labels.at(j). #choice
      ]
      #linebreak()
    ]
    #linebreak()
  ]
]


#if exam.identification.len() > 0 [
  = Identification

  #context {
    let blank-width = (
      exam.identification
        .map(item => measure(text(item.answer)).width)
        .fold(0pt, calc.max)
      + 1em
    )

    for (i, item) in exam.identification.enumerate() [
      #box([#line(length: blank-width) #place(top + center, float: true, clearance: .2em, answer(item.answer))]) *#(i + 1).* #item.question
      #linebreak()
    ]
  }
]

#if exam.trueFalse.len() > 0 [
  = True or False

  #context {
    let blank-width = (
      exam.trueFalse
        .map(item => measure(text(bool-to-str(item.answer))).width)
        .fold(0pt, calc.max)
      + 1em
    )

    for (i, item) in exam.trueFalse.enumerate() [
      #box([#line(length: blank-width ) #place(top + center, float: true, clearance: .1em, answer(bool-to-str(item.answer)))]) *#(i + 1).* #item.question
      #linebreak()
    ]
  }
]
