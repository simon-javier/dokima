import {
  Box,
  Button,
  Container,
  Group,
  NumberInput,
  SimpleGrid,
  Title,
} from "@mantine/core";
import { useForm } from "@mantine/form";
import { UploadDocument } from "./UploadDocument/UploadDocument";
import { useState } from "react";

export default function ExamForm() {
  const form = useForm({
    initialValues: {
      name: "",
      email: "",
      subject: "",
      message: "",
    },
    validate: {
      name: (value) => value.trim().length < 2,
      email: (value) => !/^\S+@\S+$/.test(value),
      subject: (value) => value.trim().length === 0,
    },
  });

  const [mcqCount, setMcqCount] = useState<number | string>(10);
  const [identificationCount, setIdentificationCount] = useState<
    number | string
  >(5);
  const [tfCount, setTfCount] = useState<number | string>(5);

  return (
    <Container strategy="grid" size={500} mt={30}>
      <Box>
        <form onSubmit={form.onSubmit(() => {})}>
          <Title
            order={2}
            size="h1"
            style={{ fontFamily: "Outfit, var(--mantine-font-family)" }}
            fw={900}
            ta="center"
          >
            Upload Document
          </Title>
          <UploadDocument />

          <SimpleGrid cols={{ base: 1 }} mt="xl" p="md">
            <NumberInput
              label="Multiple Choice"
              description="How many MCQs?"
              value={mcqCount}
              onChange={setMcqCount}
            />
            <NumberInput
              label="Identification"
              description="How many Idenfication Questions?"
              value={identificationCount}
              onChange={setIdentificationCount}
            />
            <NumberInput
              label="True/False"
              description="How many True/False Questions?"
              value={tfCount}
              onChange={setTfCount}
            />
          </SimpleGrid>

          <Group justify="center" mt="xl">
            <Button type="submit" size="md">
              Generate Exam
            </Button>
          </Group>
        </form>
      </Box>
    </Container>
  );
}
