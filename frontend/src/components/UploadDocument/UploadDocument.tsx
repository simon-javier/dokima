import { useRef, type ReactNode } from "react";
import { IconCloudUpload, IconDownload, IconX } from "@tabler/icons-react";
import { Button, Group, Text, useMantineTheme } from "@mantine/core";
import { Dropzone, MIME_TYPES } from "@mantine/dropzone";
import classes from "./UploadDocument.module.css";

type UploadDocumentProps = {
  file: File | null;
  error?: ReactNode;
  onDrop: (file: File) => void;
  onReject?: (message: string) => void;
  onClear?: () => void;
};

export const MAX_FILE_SIZE = 30 * 1024 ** 2;

export function UploadDocument({
  file,
  error,
  onDrop,
  onReject,
  onClear,
}: UploadDocumentProps) {
  const theme = useMantineTheme();
  const openRef = useRef<() => void>(null);

  return (
    <div className={classes.wrapper}>
      <Dropzone
        openRef={openRef}
        className={classes.dropzone}
        radius="md"
        accept={[MIME_TYPES.pdf]}
        maxSize={MAX_FILE_SIZE}
        aria-label="Drop files here"
        aria-invalid={Boolean(error)}
        multiple={false}
        onDrop={(files) => {
          const dropped = files[0];
          if (dropped) onDrop(dropped);
        }}
        onReject={(rejections) => {
          const message =
            rejections[0]?.errors[0]?.message ?? "File was rejected.";
          onReject?.(message);
        }}
      >
        <div style={{ pointerEvents: "none" }}>
          <Group justify="center">
            <Dropzone.Accept>
              <IconDownload
                size={50}
                color={theme.colors.blue[6]}
                stroke={1.5}
              />
            </Dropzone.Accept>
            <Dropzone.Reject>
              <IconX size={50} color={theme.colors.red[6]} stroke={1.5} />
            </Dropzone.Reject>
            <Dropzone.Idle>
              <IconCloudUpload
                size={50}
                stroke={1.5}
                className={classes.icon}
              />
            </Dropzone.Idle>
          </Group>

          <Text ta="center" fw={700} fz="lg" mt="xl">
            <Dropzone.Accept>Drop files here</Dropzone.Accept>
            <Dropzone.Reject>Pdf file less than 30mb</Dropzone.Reject>
            <Dropzone.Idle>Upload Document</Dropzone.Idle>
          </Text>

          <Text className={classes.description}>
            Drag&apos;n&apos;drop files here to upload. We can accept only{" "}
            <i>.pdf</i> files that are less than 30mb in size.
          </Text>
        </div>
      </Dropzone>
      {file && (
        <Group justify="space-between" mt="sm" wrap="nowrap">
          <Text size="sm" truncate>
            {file.name} · {(file.size / 1024).toFixed(0)} KB
          </Text>
          {onClear && (
            <Button
              variant="subtle"
              color="red"
              size="compact-sm"
              onClick={onClear}
            >
              Remove
            </Button>
          )}
        </Group>
      )}

      {error && (
        <Text c="red" size="sm" mt={6} role="alert">
          {error}
        </Text>
      )}

      <Button
        className={classes.control}
        size="md"
        radius="xl"
        onClick={() => openRef.current?.()}
      >
        Select files
      </Button>
    </div>
  );
}
