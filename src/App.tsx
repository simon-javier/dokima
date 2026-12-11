import "@mantine/core/styles.css";

import { MantineProvider } from "@mantine/core";
import ExamForm from "./components/ExamForm";

function App() {
  return <MantineProvider>{<ExamForm />}</MantineProvider>;
}

export default App;
