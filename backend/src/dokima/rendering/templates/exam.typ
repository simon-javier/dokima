// Exam template.
// Receives the serialized ExamQuestions JSON via `sys.inputs.exam`.

#let exam = json(bytes(sys.inputs.exam))
#let choice-labels = ("A", "B", "C", "D")

#set document(title: "Exam")
#set page(paper: "a4", margin: 2cm)
#set text(size: 11pt)

#if exam.mcqs.len() > 0 [
  = Multiple Choice

  #for (i, item) in exam.mcqs.enumerate() [
    *#(i + 1).* #item.question

    #for (j, choice) in item.choices.enumerate() [
      #choice-labels.at(j). #choice
      #linebreak()
    ]
    #linebreak()
  ]
]

#if exam.identification.len() > 0 [
  = Identification

  #for (i, item) in exam.identification.enumerate() [
    #box(line(length: 2.5cm))*#(i + 1).* #item.question
    #linebreak()
  ]
]

#if exam.trueFalse.len() > 0 [
  = True or False

  #for (i, item) in exam.trueFalse.enumerate() [
    #box(line(length: 2.5cm))*#(i + 1).* #item.question
    #linebreak()
  ]
]
