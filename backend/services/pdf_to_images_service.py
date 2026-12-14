"""
PDF to Images conversion service.
Handles converting PDF pages to images and packaging them in a ZIP file.
"""
from pathlib import Path
import io
import zipfile

import fitz  # PyMuPDF
from PIL import Image


class PdfToImagesService:
    """Service for converting PDF pages to images."""
    
    def convert_pdf_to_images_zip(
        self,
        pdf_path: str,
        output_zip_path: str,
        image_format: str = "PNG",
        dpi: int = 150
    ) -> bool:
        """
        Convert all pages of a PDF to images and save as a ZIP file.
        Renders one page at a time with PyMuPDF to keep memory usage low.
        """
        try:
            print(f"Converting PDF to images: {pdf_path}")
            print(f"Output ZIP: {output_zip_path}")
            print(f"Format: {image_format}, DPI: {dpi}")

            fmt = image_format.upper()
            ext = "png" if fmt == "PNG" else "jpg"
            base_name = Path(pdf_path).stem
            scale = max(float(dpi), 1.0) / 72.0
            mat = fitz.Matrix(scale, scale)

            doc = fitz.open(pdf_path)
            try:
                page_count = len(doc)
                with zipfile.ZipFile(output_zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
                    for page_num in range(page_count):
                        page = doc[page_num]
                        pix = page.get_pixmap(matrix=mat, alpha=False)
                        image_filename = f"{base_name}_page_{page_num + 1:03d}.{ext}"

                        if fmt == "PNG":
                            zipf.writestr(image_filename, pix.tobytes("png"))
                        else:
                            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                            buf = io.BytesIO()
                            img.save(buf, "JPEG", quality=95)
                            zipf.writestr(image_filename, buf.getvalue())
                            buf.close()
                            img.close()

                        pix = None
                        print(f"  Added: {image_filename}")
            finally:
                doc.close()

            print(f"[OK] Created ZIP with {page_count} images")
            return True
            
        except Exception as e:
            print(f"Error converting PDF to images: {e}")
            import traceback
            traceback.print_exc()
            
            # Clean up partial ZIP file
            try:
                if Path(output_zip_path).exists():
                    Path(output_zip_path).unlink()
            except Exception:
                pass
            
            raise
    
    def _convert_with_pypdf(
        self,
        pdf_path: str,
        output_zip_path: str,
        image_format: str = "PNG"
    ) -> bool:
        """
        Fallback method using PyMuPDF to render PDF pages to images.
        """
        import fitz  # PyMuPDF
        
        print("Using PyMuPDF for PDF rendering...")
        
        doc = fitz.open(pdf_path)
        base_name = Path(pdf_path).stem
        
        # Create a temporary directory for images
        temp_dir = tempfile.mkdtemp()
        
        try:
            image_files = []
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                
                # Render page to image (2x zoom for good quality)
                mat = fitz.Matrix(2, 2)
                pix = page.get_pixmap(matrix=mat)
                
                ext = 'png' if image_format.upper() == 'PNG' else 'jpg'
                image_filename = f"{base_name}_page_{page_num + 1:03d}.{ext}"
                temp_image_path = os.path.join(temp_dir, image_filename)
                
                # Save directly to the temp directory
                if image_format.upper() == 'PNG':
                    pix.save(temp_image_path)
                else:
                    # Convert to PIL for JPEG with quality setting
                    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                    img.save(temp_image_path, 'JPEG', quality=95)
                
                image_files.append((temp_image_path, image_filename))
                print(f"  Rendered: {image_filename}")
            
            doc.close()
            
            # Create ZIP file with all images
            with zipfile.ZipFile(output_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for temp_path, filename in image_files:
                    zipf.write(temp_path, filename)
                    print(f"  Added to ZIP: {filename}")
            
            print(f"[OK] Created ZIP with {len(image_files)} images")
            return True
            
        finally:
            # Clean up temp directory
            import shutil
            try:
                shutil.rmtree(temp_dir)
            except Exception as e:
                print(f"Warning: Could not clean up temp directory: {e}")
    
    def get_page_count(self, pdf_path: str) -> int:
        """
        Get the number of pages in a PDF.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Number of pages, or 0 if error
        """
        try:
            from pypdf import PdfReader
            reader = PdfReader(pdf_path)
            return len(reader.pages)
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return 0
