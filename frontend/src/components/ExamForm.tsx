import {
  Box,
  Button,
  Container,
  Group,
  NumberInput,
  SimpleGrid,
  Title,
  Text,
} from "@mantine/core";
import { useForm } from "@mantine/form";
import { MAX_FILE_SIZE, UploadDocument } from "./UploadDocument/UploadDocument";
import { useState } from "react";

type ExamFormValues = {
  pdfDocument: File | null;
  mcqCount: number | "";
  identificationCount: number | "";
  tfCount: number | "";
};

export default function ExamForm() {
  const countRule = (value: number | "") =>
    value === "" ? "Required" : value < 0 ? "Must be 0 or more" : null;

  const form = useForm<ExamFormValues>({
    initialValues: {
      pdfDocument: null,
      mcqCount: 10,
      identificationCount: 5,
      tfCount: 5,
    },
    validate: {
      pdfDocument: (file) => {
        if (!file) return "Upload a PDF file.";
        const isPdf =
          file.type === "application/pdf" ||
          file.name.toLowerCase().endsWith(".pdf");
        if (!isPdf) return "Only PDF files are allowed.";
        if (file.size > MAX_FILE_SIZE) return "Maximum file size is 30 MB.";
      },
      mcqCount: countRule,
      identificationCount: countRule,
      tfCount: countRule,
    },
    validateInputOnChange: ["pdfDocument"],
  });

  const [loading, setLoading] = useState(false);
  const [submitError, setSubmitError] = useState<string | null>(null);

  const handleSubmit = async (values: typeof form.values) => {
    setLoading(true);
    setSubmitError(null);
    try {
      const formData = new FormData();
      if (values.pdfDocument)
        formData.append("pdfDocument", values.pdfDocument);
      formData.append("mcqCount", String(values.mcqCount));
      formData.append(
        "identificationCount",
        String(values.identificationCount),
      );
      formData.append("tfCount", String(values.tfCount));

      const res = await fetch("http://localhost:8000/api/exams", {
        method: "POST",
        body: formData,
      });
      if (!res.ok) {
        throw new Error(
          `Request failed (${res.status}): ${(await res.text()).slice(0, 200)}`,
        );
      }

      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      const stem = values.pdfDocument?.name.replace(/\.pdf$/i, "") ?? "exam";

      a.href = url;
      a.download = `exam-${stem}.zip`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
    } catch (err) {
      setSubmitError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container strategy="grid" size={500} mt={30}>
      <Box>
        <form onSubmit={form.onSubmit(handleSubmit)}>
          <Title
            order={2}
            size="h1"
            style={{ fontFamily: "Outfit, var(--mantine-font-family)" }}
            fw={900}
            ta="center"
          >
            Upload Document
          </Title>
          <UploadDocument
            file={form.values.pdfDocument}
            error={form.errors.pdfDocument}
            onDrop={(file) => form.setFieldValue("pdfDocument", file)}
            onReject={(message) => form.setFieldError("pdfDocument", message)}
            onClear={() => form.setFieldValue("pdfDocument", null)}
          />

          <SimpleGrid cols={{ base: 1 }} mt="xl" p="md">
            <NumberInput
              label="Multiple Choice"
              description="How many MCQs?"
              {...form.getInputProps("mcqCount")}
            />
            <NumberInput
              label="Identification"
              description="How many Idenfication Questions?"
              {...form.getInputProps("identificationCount")}
            />
            <NumberInput
              label="True/False"
              description="How many True/False Questions?"
              {...form.getInputProps("tfCount")}
            />
          </SimpleGrid>

          {submitError && (
            <Text c="red" size="sm" ta="center" role="alert">
              {submitError}
            </Text>
          )}

          <Group justify="center" mt="xl">
            <Button type="submit" size="md" loading={loading}>
              Generate Exam
            </Button>
          </Group>
        </form>
      </Box>
    </Container>
  );
}
